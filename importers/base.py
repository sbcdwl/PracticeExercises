from abc import ABC, abstractmethod


class BaseImporter(ABC):

    @abstractmethod
    def parse(self, content: str):
        """
        返回统一格式：
        [
            {
                "subject": "",
                "stem": "",
                "options": {"A": "", "B": "", "C": "", "D": ""},
                "answer": "",
                "explanation": ""
            }
        ]
        """
        pass