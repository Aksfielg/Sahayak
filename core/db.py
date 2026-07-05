import sqlite3
import os

DB_PATH = os.path.join(os.path.dirname(os.path.dirname(__file__)), "data", "setu.db")

def get_connection():
    try:
        os.makedirs(os.path.dirname(DB_PATH), exist_ok=True)
        conn = sqlite3.connect(DB_PATH)
        conn.row_factory = sqlite3.Row
        return conn
    except Exception as e:
        print(f"Database connection error: {e}")
        return None

def init_db():
    try:
        conn = get_connection()
        if not conn:
            return
        cursor = conn.cursor()
        
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS customers (
                customer_id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT,
                age INTEGER,
                city TEXT,
                segment TEXT,
                preferred_language TEXT,
                monthly_salary_credit REAL,
                savings_balance REAL,
                savings_balance_trend TEXT,
                products_held TEXT,
                emi_due_date TEXT,
                emi_amount REAL,
                emi_status TEXT,
                life_event_flag TEXT,
                last_login_days_ago INTEGER,
                app_usage_frequency TEXT
            )
        ''')
        
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS transactions (
                transaction_id INTEGER PRIMARY KEY AUTOINCREMENT,
                customer_id INTEGER,
                date TEXT,
                category TEXT,
                amount REAL,
                FOREIGN KEY (customer_id) REFERENCES customers(customer_id)
            )
        ''')
        
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS agent_logs (
                log_id INTEGER PRIMARY KEY AUTOINCREMENT,
                customer_id INTEGER,
                run_timestamp TEXT,
                agent_name TEXT,
                input_summary TEXT,
                output_json TEXT,
                latency_ms INTEGER,
                provider_used TEXT
            )
        ''')
        
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS feedback (
                feedback_id INTEGER PRIMARY KEY AUTOINCREMENT,
                customer_id INTEGER,
                log_id INTEGER,
                response TEXT,
                timestamp TEXT,
                FOREIGN KEY (customer_id) REFERENCES customers(customer_id),
                FOREIGN KEY (log_id) REFERENCES agent_logs(log_id)
            )
        ''')
        
        conn.commit()
        
        cursor.execute('SELECT COUNT(*) FROM customers')
        count = cursor.fetchone()[0]
        
        conn.close()
        
        if count == 0:
            print("Database is empty. Running synthetic data generator...")
            from data import generate_synthetic_data
            generate_synthetic_data.generate_and_seed()
            
    except Exception as e:
        print(f"Database initialization error: {e}")

def execute_query(query, params=()):
    try:
        conn = get_connection()
        if not conn:
            return False
        cursor = conn.cursor()
        cursor.execute(query, params)
        conn.commit()
        conn.close()
        return True
    except Exception as e:
        print(f"Database execute error for query '{query}': {e}")
        return False

def fetch_all(query, params=()):
    try:
        conn = get_connection()
        if not conn:
            return []
        cursor = conn.cursor()
        cursor.execute(query, params)
        rows = cursor.fetchall()
        conn.close()
        return [dict(row) for row in rows]
    except Exception as e:
        print(f"Database fetch error for query '{query}': {e}")
        return []

# Auto-initialize DB on import
init_db()
