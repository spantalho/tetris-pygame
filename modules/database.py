import sqlite3 
import os 
import sys

def get_data_dir():
    if getattr(sys, 'frozen', False):
        base_dir = os.path.dirname(sys.executable)
    else:
        base_dir = os.path.dirname(__file__)
    
    data_dir = os.path.join(base_dir, "data")
    os.makedirs(data_dir, exist_ok=True)
    return data_dir

DB_PATH = os.path.join(get_data_dir(), "tetris.db")

def get_db_connection() -> sqlite3.Connection:
    """Estabiliza a conexão com o banco de dados SQLite e retorna o objeto de conexão."""
    os.makedirs(os.path.dirname(DB_PATH), exist_ok=True)
    return sqlite3.connect(DB_PATH)

def init_db():
    with get_db_connection() as conn:
        cursor = conn.cursor()
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS scores (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                score INTEGER NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        conn.commit()

def get_high_score() -> int:
    """Retorna o maior score registrado. Se não houver scores, retorna 0."""
    with get_db_connection() as conn:
        cursor = conn.cursor()
        cursor.execute('SELECT MAX(score) FROM scores')
        result = cursor.fetchone()
        return result[0] if result[0] is not None else 0

def update_high_score(score: int):
    """Insere um novo score no banco de dados."""
    with get_db_connection() as conn:
        cursor = conn.cursor()
        cursor.execute("INSERT INTO scores (score) VALUES (?)", (score,))
        conn.commit()