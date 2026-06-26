from services.import_service import ImportService


def run_test():
    service = ImportService()

    md = """题目：Python属于哪种语言
A 编译型
B 解释型
C 汇编
D 机器语言
答案：B
解析：Python是解释型语言

题目:1+1等于多少
A 1
B 2
C 3
D 4
答案:B
解析：基础数学"""

    count = service.import_markdown(md, subject="Python")

    print("导入题目数量:", count)


if __name__ == "__main__":
    run_test()