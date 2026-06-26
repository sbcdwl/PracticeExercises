import re
from importers.base import BaseImporter


class MarkdownImporter(BaseImporter):

    def parse(self, content: str):
        questions = []

        # 统一换行 & 去空行
        blocks = content.split("\n\n")

        for block in blocks:
            lines = block.strip().split("\n")

            if len(lines) < 2:
                continue

            stem = ""
            options = {}
            answer = ""
            explanation = ""

            for line in lines:
                # ✔ 关键：统一中英文冒号
                line = line.replace(":", "：")

                # 题干
                if line.startswith("题目") or line.startswith("问题"):
                    stem = line.split("：", 1)[-1].strip()

                # 选项
                elif line.startswith("A"):
                    options["A"] = line.split("：", 1)[-1].strip()
                elif line.startswith("B"):
                    options["B"] = line.split("：", 1)[-1].strip()
                elif line.startswith("C"):
                    options["C"] = line.split("：", 1)[-1].strip()
                elif line.startswith("D"):
                    options["D"] = line.split("：", 1)[-1].strip()

                # 答案
                elif "答案" in line:
                    answer = line.split("：", 1)[-1].strip()

                # 解析
                elif "解析" in line:
                    explanation = line.split("：", 1)[-1].strip()

            # 防止空题进入
            if stem and options and answer:
                questions.append({
                    "subject": "Default",
                    "stem": stem,
                    "options": options,
                    "answer": answer,
                    "explanation": explanation
                })

        return questions