from db.database import init_db
from db import repository


def run_test():
    print("== 初始化数据库 ==")
    init_db()

    print("== 插入测试题目 ==")
    repository.add_question(
        subject="Python",
        stem="Python属于哪种语言？",
        option_a="编译型",
        option_b="解释型",
        option_c="机器语言",
        option_d="汇编语言",
        answer="B",
        explanation="Python是解释型语言"
    )

    print("== 查询所有题目 ==")
    questions = repository.get_all_questions()

    for q in questions:
        print(q)


if __name__ == "__main__":
    run_test()