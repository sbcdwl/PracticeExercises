from db.database import init_db
from db import repository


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

    print("== 获取所有题目 ==")
    questions = repository.get_all_questions()
    print("题目数量:", len(questions))

    # 取第一题ID
    qid = questions[0][0]

    print("== 添加错题 ==")
    repository.add_wrong_question(qid)

    print("== 重复添加错题（测试去重/累加） ==")
    repository.add_wrong_question(qid)

    print("== 查询错题 ==")
    wrongs = repository.get_wrong_questions()
    print("错题列表:", wrongs)

    print("== 判断是否错题 ==")
    print(repository.is_wrong_question(qid))

    print("== 删除错题 ==")
    repository.delete_wrong_question(qid)

    print("== 再次查询错题 ==")
    wrongs = repository.get_wrong_questions()
    print("错题列表:", wrongs)


if __name__ == "__main__":
    run_test()