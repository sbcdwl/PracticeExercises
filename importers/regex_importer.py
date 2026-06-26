import re
from importers.base import BaseImporter


class RegexImporter(BaseImporter):

    def __init__(self, pattern: str):
        self.pattern = re.compile(pattern)

    def parse(self, content: str):
        results = []

        matches = self.pattern.findall(content)

        for m in matches:
            # 统一假设匹配组：
            # (stem, A, B, C, D, answer, explanation)

            results.append({
                "subject": "Regex",
                "stem": m[0],
                "options": {
                    "A": m[1],
                    "B": m[2],
                    "C": m[3],
                    "D": m[4],
                },
                "answer": m[5],
                "explanation": m[6] if len(m) > 6 else ""
            })

        return results