from db.database import get_connection
from datetime import datetime


# =========================
# 题库相关
# =========================

def add_question(subject, stem, option_a, option_b, option_c, option_d, answer, explanation=None):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO question
        (subject, stem, option_a, option_b, option_c, option_d, answer, explanation)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?)
    """, (subject, stem, option_a, option_b, option_c, option_d, answer, explanation))

    conn.commit()
    conn.close()


def get_all_questions():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM question")
    rows = cursor.fetchall()

    conn.close()
    return rows


def get_questions_by_subject(subject):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT * FROM question WHERE subject=?
    """, (subject,))

    rows = cursor.fetchall()
    conn.close()
    return rows


def get_question_by_id(qid):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT * FROM question WHERE id=?
    """, (qid,))

    row = cursor.fetchone()
    conn.close()
    return row


# =========================
# 错题系统
# =========================

def add_wrong_question(question_id):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT id, wrong_count FROM wrong_question
        WHERE question_id=?
    """, (question_id,))

    row = cursor.fetchone()

    if row:
        cursor.execute("""
            UPDATE wrong_question
            SET wrong_count = wrong_count + 1,
                last_wrong_time = ?
            WHERE question_id = ?
        """, (datetime.now().isoformat(), question_id))
    else:
        cursor.execute("""
            INSERT INTO wrong_question (question_id, wrong_count, last_wrong_time)
            VALUES (?, ?, ?)
        """, (question_id, 1, datetime.now().isoformat()))

    conn.commit()
    conn.close()


def get_wrong_questions():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT * FROM wrong_question
    """)

    rows = cursor.fetchall()
    conn.close()
    return rows


def delete_wrong_question(question_id):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        DELETE FROM wrong_question
        WHERE question_id=?
    """, (question_id,))

    conn.commit()
    conn.close()


def is_wrong_question(question_id):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT 1 FROM wrong_question
        WHERE question_id=?
    """, (question_id,))

    result = cursor.fetchone()
    conn.close()

    return result is not None