import os
from db import repository


class FileImporter:

    def __init__(self, subject: str):
        self.subject = subject

    def import_file(self, file_path: str):
        if not os.path.exists(file_path):
            raise FileNotFoundError("文件不存在")

        with open(file_path, "r", encoding="utf-8") as f:
            lines = [line.strip() for line in f.readlines()]

        questions = self._parse(lines)

        for q in questions:
            repository.add_question(
                subject=self.subject,
                stem=q["stem"],
                option_a=q["A"],
                option_b=q["B"],
                option_c=q["C"],
                option_d=q["D"],
                answer=q["answer"],
                explanation=""
            )

        return len(questions)

    # =========================
    # 核心解析逻辑
    # =========================
    def _parse(self, lines):
        questions = []

        i = 0
        n = len(lines)

        while i < n:
            line = lines[i]

            # 跳空行
            if not line:
                i += 1
                continue

            # ===== 解析题干 =====
            if self._is_question_start(line):
                stem = line.split(".", 1)[-1].strip()

                # 下一4行必须是选项
                A = B = C = D = ""

                i += 1
                if i < n and lines[i].startswith("A"):
                    A = lines[i].split(".", 1)[-1].strip()

                i += 1
                if i < n and lines[i].startswith("B"):
                    B = lines[i].split(".", 1)[-1].strip()

                i += 1
                if i < n and lines[i].startswith("C"):
                    C = lines[i].split(".", 1)[-1].strip()

                i += 1
                if i < n and lines[i].startswith("D"):
                    D = lines[i].split(".", 1)[-1].strip()

                # ===== 答案行 =====
                i += 1
                answer = ""
                if i < n:
                    ans_line = lines[i]
                    if "." in ans_line:
                        answer = ans_line.split(".", 1)[-1].strip()

                questions.append({
                    "stem": stem,
                    "A": A,
                    "B": B,
                    "C": C,
                    "D": D,
                    "answer": answer
                })

            i += 1

        return questions

    def _is_question_start(self, line: str):
        return line and line[0].isdigit() and "." in line