import sqlite3

DB_NAME = 'churn_predictions.db'


def init_db():
  with sqlite3.connect(DB_NAME) as conn:
    cursor = conn.cursor()
    cursor.execute("""
            CREATE TABLE IF NOT EXISTS predictions (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                customer_id TEXT,
                tenure INTEGER,
                monthly_charges REAL,
                total_charges REAL,
                contract TEXT,
                internet_service TEXT,
                churn_probability REAL,
                prediction INTEGER,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)
    conn.commit()


def save_prediction(
    tenure,
    monthly_charges,
    total_charges,
    contract,
    internet_service,
    prob,
    pred,
    customer_id,
):
  with sqlite3.connect(DB_NAME) as conn:
    cursor = conn.cursor()
    cursor.execute(
        """
            INSERT INTO predictions (
                tenure, monthly_charges, total_charges, contract,
                internet_service, churn_probability, prediction, customer_id
            )
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """,
        (
            tenure,
            monthly_charges,
            total_charges,
            contract,
            internet_service,
            prob,
            pred,
            customer_id,
        ),
    )
    conn.commit()

def get_all_predictions():
  with sqlite3.connect(DB_NAME) as conn:
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM predictions ORDER BY created_at DESC')
    return [dict(row) for row in cursor.fetchall()]
