from flask import Flask, render_template, request, redirect, url_for, session, flash, Response, g
import sqlite3, csv, io, re, os, secrets, json
import time
import logging
import psycopg
from psycopg.rows import dict_row
from psycopg_pool import ConnectionPool
from pathlib import Path
from datetime import datetime
from contextlib import contextmanager
from learnloop.analyzer import analyze_request
from learnloop.prerequisites import identify_prerequisites
from learnloop.assessment import generate_diagnostic_questions, evaluate_answers
from learnloop.recommendations import generate_adaptive_recommendations
from learnloop.lesson_engine import build_personalized_learning_path

app = Flask(__name__)
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("learnloop.performance")


@app.before_request
def start_request_timer():
    request.environ["learnloop.started_at"] = time.perf_counter()


@app.after_request
def log_request_duration(response):
    started_at = request.environ.get("learnloop.started_at")

    if started_at is not None:
        duration_ms = (time.perf_counter() - started_at) * 1000

        logger.info(
            "PERFORMANCE %s %s status=%s duration_ms=%.2f",
            request.method,
            request.path,
            response.status_code,
            duration_ms,
        )

    return response


DB_PATH = Path(__file__).with_name('learning_data.db')
SECRET_PATH = Path(__file__).with_name('.learnloop_secret')


# Keep the browser session valid across server restarts. A random key on every
# launch invalidates the session cookie and makes existing requests appear missing.
def load_secret_key():
    configured = os.environ.get('LEARNLOOP_SECRET')
    if configured:
        return configured
    if SECRET_PATH.exists():
        return SECRET_PATH.read_text(encoding='utf-8').strip()
    value = secrets.token_hex(32)
    SECRET_PATH.write_text(value, encoding='utf-8')
    return value


app.secret_key = load_secret_key()

# Curated starter modules. The platform accepts broad prompts, but only these modules
# have built-in reviewed lessons/questions in this beta.
MODULES = {
    'algebra': {
        'subject': 'Mathematics',
        'topic': 'Algebra: expressions and equations',
        'level': 'School / foundation',
        'intro': 'Algebra uses symbols to represent numbers and relationships. The goal is to preserve equality while simplifying expressions or solving for unknowns.',
        'concepts': [
            ('Like terms', 'Terms with the same variable part can be combined. For example, 3x + 2x = 5x, while 3x + 2 cannot be combined.'),
            ('Distributive property', 'Multiply the factor outside brackets by every term inside: a(b + c) = ab + ac.'),
            ('Linear equations', 'Whatever operation you apply to one side of an equation, apply to the other side too.')
        ],
        'examples': [
            ('Expand 3(x + 4)', '3×x + 3×4 = 3x + 12.'),
            ('Simplify 8x − 3x + 2', 'Combine the x terms: (8−3)x + 2 = 5x + 2.'),
            ('Solve 2x + 6 = 14', 'Subtract 6: 2x = 8. Divide by 2: x = 4.')
        ],
        'questions': [
            ('Expand: 3(x + 4)', '3x+12', 'Multiply 3 by both terms: 3·x + 3·4.', 'distributive'),
            ('Expand: 4(x − 3)', '4x-12', 'Multiply 4 by x and by −3. Preserve the negative sign.', 'sign'),
            ('Simplify: 3x + 2x − 4', '5x-4', 'Combine coefficients of x; keep the constant separate.', 'like_terms'),
            ('Solve: 2x + 6 = 14', '4', 'Subtract 6 from both sides, then divide by 2.', 'equation'),
            ('Expand: −2(x + 6)', '-2x-12', 'The negative factor multiplies both terms.', 'sign'),
            ('Simplify: 7 + 2x + 3', '2x+10', 'Combine the constants 7 and 3.', 'like_terms')
        ]
    },
    'thermodynamics': {
        'subject': 'Chemistry / Chemical Engineering',
        'topic': 'Chemical thermodynamics: foundations',
        'level': 'Senior school / UG foundation',
        'intro': 'Thermodynamics studies energy, heat, work and the direction of physical and chemical processes. A careful solution begins by defining the system and its surroundings, then applying a consistent sign convention.',
        'concepts': [
            ('System and surroundings', 'The system is the part being studied. Everything outside it is the surroundings. A boundary separates them.'),
            ('First law', 'Energy is conserved. Using the chemistry convention, ΔU = q + w, where q is heat absorbed by the system and w is work done on the system.'),
            ('Enthalpy', 'H = U + pV. At constant pressure, with only pressure–volume work, the heat exchanged is qₚ = ΔH.'),
            ('State functions', 'U, H, S and G depend on the state, not the path. Heat and work are path-dependent.')
        ],
        'examples': [
            ('A system absorbs 50 J of heat and has 20 J of work done on it', 'ΔU = q + w = 50 J + 20 J = 70 J.'),
            ('At constant pressure a reaction releases 35 kJ of heat', 'For the stated conditions, ΔH = qₚ = −35 kJ.')
        ],
        'questions': [
            ('A system absorbs 80 J of heat and 30 J of work is done on it. Find ΔU.', '110 J', 'Use ΔU = q + w. Both quantities are positive under the stated chemistry sign convention.', 'first_law'),
            ('A system releases 25 kJ of heat at constant pressure. What is ΔH?', '-25 kJ', 'Heat released by the system is negative: qₚ = ΔH.', 'enthalpy'),
            ('Which is a state function: heat, work, or internal energy?', 'internal energy', 'Internal energy depends only on the state, unlike heat and work.', 'state_function')
        ]
    },
    'motion': {
        'subject': 'Physics',
        'topic': 'Kinematics: motion in one dimension',
        'level': 'School / UG foundation',
        'intro': 'Kinematics describes motion without analysing its causes. Choose a positive direction first and keep signs consistent.',
        'concepts': [
            ('Displacement and distance', 'Distance is total path length; displacement is the change in position and includes direction.'),
            ('Velocity', 'Average velocity is displacement divided by elapsed time.'),
            ('Constant acceleration', 'For constant acceleration: v = u + at; s = ut + ½at²; v² = u² + 2as.')
        ],
        'examples': [
            ('A body starts from rest and accelerates at 2 m/s² for 3 s', 'v = u + at = 0 + 2×3 = 6 m/s.')
        ],
        'questions': [
            ('A body starts from rest and accelerates at 3 m/s² for 4 s. Find its final velocity.', '12 m/s', 'Use v = u + at with u = 0.', 'kinematics'),
            ('A runner travels 100 m in 20 s at constant speed. Find the speed.', '5 m/s', 'Speed = distance ÷ time.', 'speed')
        ]
    },
    'cells': {
        'subject': 'Biology',
        'topic': 'Cell biology: foundations',
        'level': 'School / UG foundation',
        'intro': 'Cell biology examines the structure and function of cells, the basic units of living organisms. Relate each organelle’s structure to its role.',
        'concepts': [
            ('Cell membrane', 'A selectively permeable boundary that regulates movement of substances.'),
            ('Nucleus', 'Contains most of the cell’s genetic material and helps regulate cell activities.'),
            ('Mitochondria', 'Sites of most aerobic cellular respiration and major ATP production in eukaryotic cells.')
        ],
        'examples': [
            ('Why do muscle cells generally contain many mitochondria?', 'Muscle cells have high energy demands, so they need substantial ATP production.')
        ],
        'questions': [
            ('Which organelle is the main site of aerobic ATP production in eukaryotic cells?', 'mitochondria', 'Mitochondria carry out major stages of aerobic respiration.', 'organelle'),
            ('What does selectively permeable mean?', 'allows some substances to pass', 'The membrane regulates which substances cross it.', 'membrane')
        ]
    },
    'programming': {
        'subject': 'Computer Science',
        'topic': 'Python programming: fundamentals',
        'level': 'Beginner / UG foundation',
        'intro': 'Programming expresses a procedure as precise instructions a computer can execute. Start by understanding values, variables, control flow and functions.',
        'concepts': [
            ('Variables', 'A variable name refers to a value. Python assigns with =, as in score = 10.'),
            ('Conditionals', 'if/elif/else selects which block runs based on Boolean conditions.'),
            ('Loops', 'for and while repeat instructions. Make sure a while loop has a path to termination.'),
            ('Functions', 'A function packages reusable behaviour; parameters receive inputs and return sends a result back.')
        ],
        'examples': [
            ('What does total = 3 + 4; print(total) display?', '7. The expression is evaluated and the result is stored in total, then printed.')
        ],
        'questions': [
            ('What does len("learn") return in Python?', '5', 'len returns the number of characters in the string.', 'python_len'),
            ('Which Python keyword defines a function?', 'def', 'A function definition begins with def.', 'python_def')
        ]
    },
    'history': {
        'subject': 'History',
        'topic': 'The French Revolution: overview',
        'level': 'School / foundation',
        'intro': 'The French Revolution began in 1789 amid fiscal crisis, social inequality and political conflict. Study it through causes, key turning points and consequences, while distinguishing long-term pressures from immediate triggers.',
        'concepts': [
            ('Social structure', 'Pre-revolutionary France was divided into three estates, with unequal privileges and burdens.'),
            ('Fiscal crisis', 'State debt and an inequitable tax system intensified pressure on the monarchy.'),
            ('Political change', 'The revolution challenged absolute monarchy and promoted ideas of citizenship and popular sovereignty.')
        ],
        'examples': [
            ('Why is the Estates-General meeting in 1789 considered significant?', 'It brought representatives of the three estates together during a crisis and opened a struggle over political representation and authority.')
        ],
        'questions': [
            ('In which year did the French Revolution begin?', '1789', 'The Estates-General convened and revolutionary events unfolded in 1789.', 'date'),
            ('Name one major long-term cause of the French Revolution.', 'social inequality', 'Other valid causes include fiscal crisis and political exclusion.', 'cause')
        ]
    },
    'economics': {
        'subject': 'Economics',
        'topic': 'Microeconomics: demand and supply',
        'level': 'School / UG foundation',
        'intro': 'Microeconomics studies decisions by consumers and firms and how markets coordinate them. Demand and supply describe relationships between price and quantity, holding other factors constant.',
        'concepts': [
            ('Law of demand', 'Other things equal, a higher price generally reduces quantity demanded.'),
            ('Law of supply', 'Other things equal, a higher price generally increases quantity supplied.'),
            ('Equilibrium', 'Market equilibrium occurs where quantity demanded equals quantity supplied.')
        ],
        'examples': [
            ('If demand increases while supply is unchanged, what generally happens to equilibrium price?', 'It rises, because buyers compete for the available quantity.')
        ],
        'questions': [
            ('What is market equilibrium?', 'quantity demanded equals quantity supplied', 'At equilibrium, planned buying and selling quantities match.', 'equilibrium'),
            ('Other things equal, what usually happens to quantity demanded when price rises?', 'it decreases', 'This is the law of demand.', 'demand')
        ]
    },
    'circuits': {
        'subject': 'ECE / EEE',
        'topic': 'Basic electrical circuits: Ohm’s law',
        'level': 'UG foundation',
        'intro': 'Circuit analysis models voltage, current and resistance. Begin by identifying the element values and the direction/reference convention before applying a law.',
        'concepts': [
            ('Ohm’s law', 'For an ohmic conductor at constant physical conditions, V = IR.'),
            ('Current', 'Current is the rate of charge flow: I = Q/t.'),
            ('Series resistance', 'For resistors in series, equivalent resistance is the sum: Rₑq = R₁ + R₂ + …')
        ],
        'examples': [
            ('A 12 V source is connected across 4 Ω. Find current.', 'I = V/R = 12/4 = 3 A.')
        ],
        'questions': [
            ('A 10 V source is across a 5 Ω resistor. Find current.', '2 A', 'Use I = V/R.', 'ohm'),
            ('Two resistors of 3 Ω and 7 Ω are in series. Find equivalent resistance.', '10 ohm', 'Series resistances add.', 'series')
        ]
    },
    'civil': {
        'subject': 'Civil Engineering',
        'topic': 'Engineering mechanics: equilibrium',
        'level': 'UG foundation',
        'intro': 'Statics studies bodies in equilibrium. A correct solution starts with a free-body diagram and resolves forces into consistent axes.',
        'concepts': [
            ('Force balance', 'For planar equilibrium, ΣFₓ = 0 and ΣFᵧ = 0.'),
            ('Moment balance', 'The algebraic sum of moments about any point is zero for a body in equilibrium.'),
            ('Free-body diagram', 'Isolate the body and show all external forces, support reactions and applied couples.')
        ],
        'examples': [
            ('A simply supported beam carries a centred point load P. What is each support reaction for a symmetric span?', 'Each reaction is P/2, from symmetry and vertical force equilibrium.')
        ],
        'questions': [
            ('For a body in planar static equilibrium, what is the sum of horizontal forces?', 'zero', 'Equilibrium requires ΣFₓ = 0.', 'equilibrium'),
            ('A 20 kN centred point load acts on a simply supported beam. Find each reaction.', '10 kN', 'By symmetry, each support carries half the load.', 'beam')
        ]
    }
}

ALIASES = {
    'math': 'algebra', 'mathematics': 'algebra', 'algebra': 'algebra',
    'chemical thermodynamics': 'thermodynamics', 'thermodynamics': 'thermodynamics',
    'physics': 'motion', 'kinematics': 'motion', 'motion': 'motion',
    'biology': 'cells', 'cell biology': 'cells',
    'programming': 'programming', 'python': 'programming', 'computer science': 'programming', 'cse': 'programming',
    'history': 'history', 'french revolution': 'history',
    'economics': 'economics', 'microeconomics': 'economics',
    'ece': 'circuits', 'eee': 'circuits', 'electrical': 'circuits', 'circuits': 'circuits',
    'civil': 'civil', 'statics': 'civil', 'engineering mechanics': 'civil'
}

class PostgresConnection:
    def __init__(self, connection, pool=None):
        self.connection = connection
        self.pool = pool

    def execute(self, query, parameters=()):
        query = query.replace('?', '%s')
        return self.connection.execute(query, parameters)

    def commit(self):
        self.connection.commit()

    def rollback(self):
        try:
            self.connection.rollback()
        except Exception:
            pass

    def close(self):
        if self.pool is not None:
            try:
                self.pool.putconn(self.connection)
                return
            except Exception:
                pass
        try:
            self.connection.close()
        except Exception:
            pass


_pg_pool = None
_db_initialized = False


def _normalize_postgres_url(database_url):
    if database_url.startswith('postgres://'):
        return 'postgresql://' + database_url[len('postgres://'):]
    return database_url


def _get_pg_pool(database_url):
    global _pg_pool
    if _pg_pool is None:
        _pg_pool = ConnectionPool(
            conninfo=_normalize_postgres_url(database_url),
            min_size=1,
            max_size=4,
            max_idle=180,
            max_lifetime=1800,
            check=ConnectionPool.check_connection,
            open=True,
            kwargs={"row_factory": dict_row},
        )
    return _pg_pool


def _open_raw_db():
    database_url = os.environ.get('DATABASE_URL', '').strip()
    connect_started = time.perf_counter()

    if database_url:
        pool = _get_pg_pool(database_url)
        raw_connection = pool.getconn(timeout=5)
        con = PostgresConnection(raw_connection, pool=pool)
        backend = 'postgres'
    else:
        con = sqlite3.connect(DB_PATH)
        con.row_factory = sqlite3.Row
        backend = 'sqlite'

    connect_duration_ms = (time.perf_counter() - connect_started) * 1000
    logger.info(
        "PERFORMANCE db_connect backend=%s duration_ms=%.2f",
        backend,
        connect_duration_ms
    )
    return con

@contextmanager
def db():
    if 'db_con' not in g:
        g.db_con = _open_raw_db()

    try:
        yield g.db_con
    except Exception:
        g.db_con.rollback()
        raise


@app.teardown_appcontext
def close_db(error=None):
    con = g.pop('db_con', None)
    if con is not None:
        try:
            if error:
                con.rollback()
            else:
                con.commit()
        finally:
            try:
                con.close()
            except Exception:
                pass


def init_db(force=False):
    global _db_initialized
    if _db_initialized and not force:
        return

    use_postgres = bool(os.environ.get('DATABASE_URL', '').strip())

    if use_postgres:
        id_definition = 'INTEGER GENERATED BY DEFAULT AS IDENTITY PRIMARY KEY'
    else:
        id_definition = 'INTEGER PRIMARY KEY AUTOINCREMENT'

    con = _open_raw_db()
    try:
        con.execute('''
            CREATE TABLE IF NOT EXISTS learners (
                id TEXT PRIMARY KEY,
                name TEXT,
                level TEXT,
                stream TEXT,
                created_at TEXT
            )
        ''')

        con.execute(f'''
            CREATE TABLE IF NOT EXISTS attempts (
                id {id_definition},
                learner_id TEXT,
                module TEXT,
                question TEXT,
                answer TEXT,
                working TEXT,
                correct INTEGER,
                feedback TEXT,
                created_at TEXT
            )
        ''')

        con.execute(f'''
            CREATE TABLE IF NOT EXISTS learning_requests (
                id {id_definition},
                request_code TEXT UNIQUE NOT NULL,
                learner_id TEXT NOT NULL,
                name TEXT,
                education_level TEXT NOT NULL,
                stream TEXT,
                subject TEXT NOT NULL,
                topic TEXT NOT NULL,
                request_text TEXT NOT NULL,
                status TEXT NOT NULL DEFAULT 'received',
                created_at TEXT NOT NULL
            )
        ''')

        con.execute(f'''
            CREATE TABLE IF NOT EXISTS assessments (
                id {id_definition},
                assessment_code TEXT UNIQUE NOT NULL,
                request_code TEXT NOT NULL,
                learner_id TEXT NOT NULL,
                total_questions INTEGER NOT NULL,
                correct_count INTEGER NOT NULL,
                score_percentage REAL NOT NULL,
                prerequisite_scores TEXT NOT NULL,
                needs_improvement TEXT NOT NULL,
                mastered_prerequisites TEXT NOT NULL,
                recommended_next_steps TEXT NOT NULL,
                unassessed_prerequisites TEXT NOT NULL DEFAULT '[]',
                created_at TEXT NOT NULL
            )
        ''')

        if use_postgres:
            con.execute('''
                ALTER TABLE assessments
                ADD COLUMN IF NOT EXISTS
                unassessed_prerequisites
                TEXT NOT NULL DEFAULT '[]'
            ''')
        else:
            assessment_columns = {
                row['name']
                for row in con.execute('PRAGMA table_info(assessments)').fetchall()
            }

            if 'unassessed_prerequisites' not in assessment_columns:
                con.execute('''
                    ALTER TABLE assessments
                    ADD COLUMN unassessed_prerequisites
                    TEXT NOT NULL DEFAULT '[]'
                ''')

        con.commit()
        _db_initialized = True
    except Exception:
        con.rollback()
        raise
    finally:
        con.close()


try:
    init_db()
except Exception:
    logger.exception("Startup init_db deferred until first successful DB operation")


def learner_id():
    if 'learner_id' not in session:
        session['learner_id'] = secrets.token_hex(8)
    return session['learner_id']


def detect_module(prompt):
    p = prompt.lower()
    for phrase, key in sorted(ALIASES.items(), key=lambda x: len(x[0]), reverse=True):
        if phrase in p:
            return key
    return None


def detect_level(prompt):
    p = prompt.lower()
    for term in ['phd', 'doctoral', 'research level', 'postgraduate', 'post-graduate', 'pg', 'master', 'm.tech', 'm.sc', 'mba']:
        if re.search(r'\b' + re.escape(term) + r'\b', p):
            return 'Postgraduate / research'
    for term in ['undergraduate', 'b.tech', 'b.e', 'b.sc', 'bca', 'bba', 'ug', 'engineering', 'first year', 'second year', 'third year', 'final year', 'cse', 'ece', 'eee', 'civil engineering']:
        if re.search(r'\b' + re.escape(term) + r'\b', p):
            return 'Undergraduate'
    for term in ['grade 10', 'class 10', 'grade 11', 'class 11', 'grade 12', 'class 12', 'school', 'jee', 'neet']:
        if term in p:
            return 'School / entrance preparation'
    return 'Not specified'


def normalize(s):
    return re.sub(r'\s+', '', (s or '').lower().replace('−', '-').replace('×', '*').replace('·', '*'))


def check_answer(module, q, submitted):
    a = normalize(submitted)
    expected = normalize(q['answer'])
    if a == expected:
        return True, 'Correct. Your response matches the expected answer.'
    if module == 'thermodynamics' and a in {'110j', '110joules'}:
        return True, 'Correct. ΔU = 110 J.'
    if module == 'thermodynamics' and a in {'-25kj', '-25kilojoules'}:
        return True, 'Correct. Heat released is negative under this convention.'
    if module == 'motion' and a in {'12m/s', '12ms-1'}:
        return True, 'Correct. The final velocity is 12 m/s.'
    if module == 'motion' and a in {'5m/s', '5ms-1'}:
        return True, 'Correct. The speed is 5 m/s.'
    if module == 'circuits' and a in {'2a', '2amp', '2amps'}:
        return True, 'Correct. Current is 2 A.'
    if module == 'circuits' and a in {'10ohm', '10ω', '10ohms'}:
        return True, 'Correct. The equivalent resistance is 10 Ω.'
    if module == 'civil' and a in {'10kn', '10kilonewtons'}:
        return True, 'Correct. Each support reaction is 10 kN.'
    if module == 'history' and a in {'1789', '1789ad'}:
        return True, 'Correct. The French Revolution began in 1789.'
    if module == 'cells' and a in {'mitochondria', 'mitochondrion'}:
        return True, 'Correct. Mitochondria are the main site of aerobic ATP production.'
    topic = q.get('tag', '')
    if topic == 'sign':
        return False, 'Check the sign of each term. A negative factor multiplies every term inside the brackets.'
    if topic == 'distributive':
        return False, 'Check whether the outside factor was multiplied by every term inside the brackets.'
    if topic == 'like_terms':
        return False, 'Group only like terms. Combine coefficients of the same variable and keep constants separate.'
    if topic == 'equation':
        return False, 'Use the same inverse operation on both sides, then isolate the variable.'
    return False, 'Not quite. Review the concept and worked example, then try the follow-up question. This beta uses curated answer checks; it cannot reliably infer every possible misconception.'


@app.route('/', methods=['GET', 'HEAD'])
def index():
    if request.method == 'HEAD':
        return Response(status=200)

    init_db()
    lid = learner_id()
    with db() as con:
        stats = con.execute(
            'SELECT COUNT(*) AS n, COALESCE(SUM(correct), 0) AS c FROM attempts WHERE learner_id=?',
            (lid,)
        ).fetchone()
        recent = con.execute(
            'SELECT * FROM attempts WHERE learner_id=? ORDER BY id DESC LIMIT 6',
            (lid,)
        ).fetchall()
        request_count = con.execute(
            'SELECT COUNT(*) AS request_count FROM learning_requests WHERE learner_id=?',
            (lid,)
        ).fetchone()['request_count']

    return render_template(
        'index.html',
        modules=MODULES,
        stats=stats,
        recent=recent,
        learner=session.get('name', ''),
        request_count=request_count
    )


@app.route('/submit-request', methods=['GET', 'POST'])
def submit_request():
    """Store a student's learning goal without claiming that AI has processed it."""
    if request.method == 'GET':
        return redirect(url_for('index') + '#learning-request')

    init_db()
    name = request.form.get('name', '').strip()[:60]
    level = request.form.get('education_level', '').strip()[:80]
    stream = request.form.get('stream', '').strip()[:100]
    subject = request.form.get('subject', '').strip()[:100]
    topic = request.form.get('topic', '').strip()[:160]
    details = request.form.get('request_text', '').strip()[:5000]
    if not level or not subject or not topic or not details:
        flash('Please complete education level, subject, topic and learning goal.')
        return redirect(url_for('index') + '#learning-request')
    if len(details) < 10:
        flash('Please describe your learning goal in at least 10 characters.')
        return redirect(url_for('index') + '#learning-request')
    lid = learner_id()
    code = 'LL-' + secrets.token_hex(4).upper()
    created = datetime.now().astimezone().isoformat(timespec='seconds')
    with db() as con:
        con.execute(
            """INSERT INTO learning_requests(
                request_code, learner_id, name, education_level, stream,
                subject, topic, request_text, status, created_at
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, 'received', ?)""",
            (code, lid, name, level, stream, subject, topic, details, created)
        )
    if name:
        session['name'] = name
    return redirect(url_for('request_received', request_code=code))


@app.route('/request-received/<request_code>')
def request_received(request_code):
    init_db()

    with db() as con:
        item = con.execute(
            'SELECT * FROM learning_requests WHERE request_code=? AND learner_id=?',
            (request_code, learner_id())
        ).fetchone()

    if item is None:
        flash('That request could not be found in this browser session.')
        return redirect(url_for('index'))

    analysis = analyze_request(dict(item))

    return render_template(
        'request_received.html',
        item=item,
        analysis=analysis
    )


@app.route('/assessment/<request_code>')
def start_assessment(request_code):
    init_db()

    with db() as con:
        item = con.execute(
            'SELECT * FROM learning_requests WHERE request_code=? AND learner_id=?',
            (request_code, learner_id())
        ).fetchone()

    if item is None:
        flash('That request could not be found in this browser session.')
        return redirect(url_for('index'))

    prerequisites = identify_prerequisites(
        item['subject'],
        item['topic']
    )

    try:
        questions = generate_diagnostic_questions(
            prerequisites,
            topic=item['topic']
        )
    except ValueError as error:
        return render_template(
            'assessment_unavailable.html',
            item=item,
            message=str(error)
        ), 200

    assessed_prerequisites = {
        question.prerequisite for question in questions
    }

    unassessed_prerequisites = [
        prerequisite
        for prerequisite in prerequisites
        if prerequisite not in assessed_prerequisites
    ]

    return render_template(
        'assessment.html',
        item=item,
        questions=questions,
        unassessed_prerequisites=unassessed_prerequisites
    )


@app.route('/assessment/<request_code>/submit', methods=['POST'])
def submit_assessment(request_code):
    init_db()

    with db() as con:
        item = con.execute(
            'SELECT * FROM learning_requests WHERE request_code=? AND learner_id=?',
            (request_code, learner_id())
        ).fetchone()

    if item is None:
        flash('That request could not be found in this browser session.')
        return redirect(url_for('index'))

    prerequisites = identify_prerequisites(
        item['subject'],
        item['topic']
    )

    questions = generate_diagnostic_questions(
        prerequisites,
        topic=item['topic']
    )

    assessed_prerequisites = {
        question.prerequisite for question in questions
    }

    unassessed_prerequisites = [
        prerequisite
        for prerequisite in prerequisites
        if prerequisite not in assessed_prerequisites
    ]

    answers = []

    for index, question in enumerate(questions):
        answer = request.form.get(f'answer_{index}', '').strip()

        if answer not in question.options:
            flash('Please answer every question using the available options.')
            return redirect(url_for(
                'start_assessment',
                request_code=request_code
            ))

        answers.append(answer)

    result = evaluate_answers(questions, answers)

    question_results = []

    for index, (question, answer) in enumerate(zip(questions, answers)):
        is_correct = (
            isinstance(answer, str)
            and answer.strip().casefold()
            == question.correct_answer.strip().casefold()
        )

        question_results.append({
            'number': index + 1,
            'prerequisite': question.prerequisite,
            'question': question.question,
            'selected_answer': answer,
            'correct_answer': question.correct_answer,
            'explanation': question.explanation,
            'is_correct': is_correct
        })

    recommendations = generate_adaptive_recommendations(result)
    assessment_code = secrets.token_hex(8)
    created_at = datetime.now().astimezone().isoformat(timespec='seconds')

    with db() as con:
        con.execute(
            '''INSERT INTO assessments (
                assessment_code,
                request_code,
                learner_id,
                total_questions,
                correct_count,
                score_percentage,
                prerequisite_scores,
                needs_improvement,
                mastered_prerequisites,
                recommended_next_steps,
                unassessed_prerequisites,
                created_at
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)''',
            (
                assessment_code,
                request_code,
                learner_id(),
                result.total_questions,
                result.correct_count,
                result.score_percentage,
                json.dumps(result.prerequisite_scores),
                json.dumps(result.needs_improvement),
                json.dumps(recommendations.mastered_prerequisites),
                json.dumps(recommendations.recommended_next_steps),
                json.dumps(unassessed_prerequisites),
                created_at
            )
        )

    return render_template(
        'assessment_results.html',
        item=item,
        result=result,
        recommendations=recommendations,
        assessment_code=assessment_code,
        question_results=question_results,
        unassessed_prerequisites=unassessed_prerequisites
    )


@app.route('/learning-path/<assessment_code>')
def personalized_learning_path(assessment_code):
    init_db()

    with db() as con:
        assessment = con.execute(
            'SELECT * FROM assessments WHERE assessment_code=? AND learner_id=?',
            (assessment_code, learner_id())
        ).fetchone()

    if assessment is None:
        flash('The requested assessment could not be found.')
        return redirect(url_for('my_requests'))

    with db() as con:
        item = con.execute(
            'SELECT * FROM learning_requests WHERE request_code=? AND learner_id=?',
            (assessment['request_code'], learner_id())
        ).fetchone()

    if item is None:
        flash('The original learning request could not be found.')
        return redirect(url_for('my_requests'))

    prerequisite_scores = json.loads(
        assessment['prerequisite_scores']
    )

    unassessed_prerequisites = json.loads(
        assessment['unassessed_prerequisites']
    )

    learning_path = build_personalized_learning_path(
        prerequisite_scores,
        item['topic'],
        unassessed_prerequisites
    )

    return render_template(
        'learning_path.html',
        item=item,
        assessment=assessment,
        learning_path=learning_path
    )


@app.route('/my-requests')
def my_requests():
    init_db()
    with db() as con:
        items = con.execute(
            'SELECT * FROM learning_requests WHERE learner_id=? ORDER BY id DESC',
            (learner_id(),)
        ).fetchall()
    return render_template('my_requests.html', items=items)


@app.route('/api/requests', methods=['POST'])
def api_create_request():
    """JSON endpoint for future clients; returns the stored request identifier."""
    init_db()
    data = request.get_json(silent=True)
    if not isinstance(data, dict):
        return {'error': 'Send a JSON object.'}, 400
    required = ['education_level', 'subject', 'topic', 'request_text']
    if any(not str(data.get(key, '')).strip() for key in required):
        return {'error': 'education_level, subject, topic and request_text are required.'}, 400
    details = str(data['request_text']).strip()
    if len(details) < 10:
        return {'error': 'request_text must contain at least 10 characters.'}, 400
    lid = learner_id()
    code = 'LL-' + secrets.token_hex(4).upper()
    created = datetime.now().astimezone().isoformat(timespec='seconds')
    with db() as con:
        con.execute(
            """INSERT INTO learning_requests(
                request_code, learner_id, name, education_level, stream,
                subject, topic, request_text, status, created_at
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, 'received', ?)""",
            (code, lid, '', str(data['education_level']).strip()[:80], '',
             str(data['subject']).strip()[:100], str(data['topic']).strip()[:160],
             details[:5000], created)
        )
    return {'request_code': code, 'status': 'received'}, 201