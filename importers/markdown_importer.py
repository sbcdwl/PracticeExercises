import re
from importers.base import BaseImporter


class MarkdownImporter(BaseImporter):

    def parse(self, content: str):
        questions = []

        blocks = content.split("\n\n")

        for block in blocks:
            lines = block.strip().split("\n")
            if len(lines) < 6:
                continue

            stem = lines[0].replace("题目：", "").strip()

            options = {}
            answer = ""
            explanation = ""

            for line in lines[1:]:
                if line.startswith("A"):
                    options["A"] = line[2:].strip()
                elif line.startswith("B"):
                    options["B"] = line[2:].strip()
                elif line.startswith("C"):
                    options["C"] = line[2:].strip()
                elif line.startswith("D"):
                    options["D"] = line[2:].strip()
                elif "答案" in line:
                    answer = line.split("：")[-1].strip()
                elif "解析" in line:
                    explanation = line.split("：")[-1].strip()

            questions.append({
                "subject": "Default",
                "stem": stem,
                "options": options,
                "answer": answer,
                "explanation": explanation
            })

        return questions