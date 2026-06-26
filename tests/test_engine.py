from core.quiz_engine import QuizEngine
from db import repository
from db.database import init_db


def run_test():
    print("== 初始化数据库 ==")
    init_db()

    print("== 插入测试题目 ==")
    repository.add_question(
        subject="Python",
        stem="Python是解释型语言吗？",
        option_a="是",
        option_b="不是",
        option_c="部分是",
        option_d="不确定",
        answer="A",
        explanation="Python是解释型语言"
    )

    repository.add_question(
        subject="Python",
        stem="以下哪个是列表类型？",
        option_a="tuple",
        option_b="dict",
        option_c="list",
        option_d="set",
        answer="C",
        explanation="list是列表"
    )

    print("== 初始化QuizEngine ==")
    engine = QuizEngine(subject="Python")

    print("== 当前题目 ==")
    print(engine.current_question())

    print("== 答题（错误答案） ==")
    result = engine.check_answer("B")
    print("结果:", result)

    print("== 下一题 ==")
    engine.next_question()
    print(engine.current_question())

    print("== 答题（正确答案） ==")
    result = engine.check_answer("C")
    print("结果:", result)

    print("== 错题列表 ==")
    wrongs = repository.get_wrong_questions()
    print(wrongs)


if __name__ == "__main__":
    run_test()