import sqlite3
from config import DB_PATH

def init_db():
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute('''
        create table if not exists conversation (
            user_id text,
            message text,
            response text,
            timestamp datetime default current_timestamp
        )
    ''')
    conn.commit()
    conn.close()

def save_conversation(user_id, message, response):
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute('''
        insert into conversation (user_id, message, response) values (?, ?, ?)
    ''', (user_id, message, response))
    conn.commit()
    conn.close()

def get_conversation_history(user_id, limit=20):
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute('''
        select message, response, timestamp from conversation where user_id = ? order by timestamp desc limit ?
    ''', (user_id, limit))
    rows = c.fetchall()
    conn.close()
    return rows

init_db()