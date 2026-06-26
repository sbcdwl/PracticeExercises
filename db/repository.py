import sqlite3
from datetime import datetime

DB_PATH = "app.db"


def get_connection():
    conn = sqlite3.connect(DB_PATH)
    return conn


def init_db():
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
    CREATE TABLE IF NOT EXISTS questions (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        subject TEXT,
        stem TEXT,
        option_a TEXT,
        option_b TEXT,
        option_c TEXT,
        option_d TEXT,
        answer TEXT,
        explanation TEXT
    )
    """)

    cur.execute("""
    CREATE TABLE IF NOT EXISTS wrong_questions (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        question_id INTEGER,
        wrong_count INTEGER DEFAULT 1,
        last_time TEXT
    )
    """)

    conn.commit()
    conn.close()


# =========================
# 基础查询
# =========================
def get_all_questions():
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("SELECT * FROM questions")
    rows = cur.fetchall()

    conn.close()
    return rows


# =========================
# 插入题目
# =========================
def add_question(subject, stem, option_a, option_b, option_c, option_d, answer, explanation=""):
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
    INSERT INTO questions
    (subject, stem, option_a, option_b, option_c, option_d, answer, explanation)
    VALUES (?, ?, ?, ?, ?, ?, ?, ?)
    """, (subject, stem, option_a, option_b, option_c, option_d, answer, explanation))

    conn.commit()
    conn.close()


# =========================
# 错题系统
# =========================
def add_wrong(question_id):
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
    SELECT wrong_count FROM wrong_questions WHERE question_id=?
    """, (question_id,))

    row = cur.fetchone()

    if row:
        cur.execute("""
        UPDATE wrong_questions
        SET wrong_count = wrong_count + 1,
            last_time = ?
        WHERE question_id = ?
        """, (datetime.now().isoformat(), question_id))
    else:
        cur.execute("""
        INSERT INTO wrong_questions (question_id, wrong_count, last_time)
        VALUES (?, 1, ?)
        """, (question_id, datetime.now().isoformat()))

    conn.commit()
    conn.close()


def get_wrong_questions():
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("SELECT * FROM wrong_questions")
    rows = cur.fetchall()

    conn.close()
    return rows


def delete_wrong_question(question_id):
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("DELETE FROM wrong_questions WHERE question_id=?", (question_id,))

    conn.commit()
    conn.close()


# =========================
# 清库（你刚刚缺的函数）
# =========================
def clear_all():
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("DELETE FROM questions")
    cur.execute("DELETE FROM wrong_questions")

    conn.commit()
    conn.close()