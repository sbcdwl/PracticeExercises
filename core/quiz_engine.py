from db import repository
from db.database import init_db


class QuizEngine:
    def __init__(self, subject=None, only_wrong=False):
        init_db()

        self.subject = subject
        self.only_wrong = only_wrong

        self.index = 0
        self.questions = []

        # 统计
        self.correct_count = 0
        self.total_answered = 0

        self.load_questions()

    def load_questions(self):
        if self.only_wrong:
            wrongs = repository.get_wrong_questions()
            ids = [w[1] for w in wrongs]

            self.questions = [
                repository.get_question_by_id(qid)
                for qid in ids
                if repository.get_question_by_id(qid)
            ]
        else:
            if self.subject:
                self.questions = repository.get_questions_by_subject(self.subject)
            else:
                self.questions = repository.get_all_questions()

        self.index = 0

    def current_question(self):
        if not self.questions:
            return None
        return self.questions[self.index]

    def next_question(self):
        if self.index < len(self.questions) - 1:
            self.index += 1
            return self.current_question()
        return None

    def prev_question(self):
        if self.index > 0:
            self.index -= 1
            return self.current_question()
        return None

    def check_answer(self, answer):
        q = self.current_question()
        if not q:
            return None

        correct = (answer == q[7])

        self.total_answered += 1

        if correct:
            self.correct_count += 1
        else:
            repository.add_wrong_question(q[0])

        return correct

    def accuracy(self):
        if self.total_answered == 0:
            return 0
        return round(self.correct_count / self.total_answered * 100, 2)

    def progress(self):
        if not self.questions:
            return (0, 0)
        return (self.index + 1, len(self.questions))