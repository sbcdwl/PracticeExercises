from db.database import get_connection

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

def get_questions_by_subject(subject):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT * FROM question WHERE subject=?
    """, (subject,))

    rows = cursor.fetchall()
    conn.close()
    return rows

def get_all_questions():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM question")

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

