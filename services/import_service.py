from db import repository
from importers.markdown_importer import MarkdownImporter
from importers.regex_importer import RegexImporter


class ImportService:

    def import_markdown(self, content: str, subject="Default"):
        importer = MarkdownImporter()
        questions = importer.parse(content)

        for q in questions:
            repository.add_question(
                subject=subject,
                stem=q["stem"],
                option_a=q["options"].get("A", ""),
                option_b=q["options"].get("B", ""),
                option_c=q["options"].get("C", ""),
                option_d=q["options"].get("D", ""),
                answer=q["answer"],
                explanation=q["explanation"]
            )

        return len(questions)

    def import_regex(self, content: str, pattern: str, subject="Regex"):
        importer = RegexImporter(pattern)
        questions = importer.parse(content)

        for q in questions:
            repository.add_question(
                subject=subject,
                stem=q["stem"],
                option_a=q["options"].get("A", ""),
                option_b=q["options"].get("B", ""),
                option_c=q["options"].get("C", ""),
                option_d=q["options"].get("D", ""),
                answer=q["answer"],
                explanation=q["explanation"]
            )

        return len(questions)