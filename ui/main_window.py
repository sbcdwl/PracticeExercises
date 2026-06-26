from PyQt5.QtWidgets import (
    QMainWindow, QWidget, QVBoxLayout,
    QPushButton, QLabel, QComboBox,
    QMessageBox, QHBoxLayout,
    QTabWidget, QTextEdit
)

from core.quiz_engine import QuizEngine
from db import repository
from services.import_service import ImportService


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("刷题系统 v1.0")
        self.setGeometry(200, 200, 800, 600)

        self.engine = None
        self.answered = False
        self.import_service = ImportService()

        self.tabs = QTabWidget()
        self.setCentralWidget(self.tabs)

        self.init_quiz_tab()
        self.init_import_tab()

    # =========================
    # TAB 1：刷题
    # =========================
    def init_quiz_tab(self):
        self.quiz_tab = QWidget()
        layout = QVBoxLayout()

        layout.addWidget(QLabel("选择科目"))
        self.subject_box = QComboBox()
        self.load_subjects()
        layout.addWidget(self.subject_box)

        layout.addWidget(QLabel("模式"))
        self.mode_box = QComboBox()
        self.mode_box.addItems(["全部题库", "错题模式"])
        layout.addWidget(self.mode_box)

        self.start_btn = QPushButton("开始刷题")
        self.start_btn.clicked.connect(self.start_quiz)
        layout.addWidget(self.start_btn)

        self.question_label = QLabel("")
        layout.addWidget(self.question_label)

        self.stats_label = QLabel("正确率：0% | 进度：0/0")
        layout.addWidget(self.stats_label)

        self.option_buttons = {}
        for opt in ["A", "B", "C", "D"]:
            btn = QPushButton(opt)
            btn.clicked.connect(self.make_choice)
            self.option_buttons[opt] = btn
            layout.addWidget(btn)

        control = QHBoxLayout()

        self.prev_btn = QPushButton("上一题")
        self.prev_btn.clicked.connect(self.prev_question)

        self.next_btn = QPushButton("下一题")
        self.next_btn.clicked.connect(self.next_question)

        control.addWidget(self.prev_btn)
        control.addWidget(self.next_btn)

        layout.addLayout(control)

        self.quiz_tab.setLayout(layout)
        self.tabs.addTab(self.quiz_tab, "刷题")

    # =========================
    # TAB 2：导入
    # =========================
    def init_import_tab(self):
        self.import_tab = QWidget()
        layout = QVBoxLayout()

        layout.addWidget(QLabel("Markdown导入"))

        self.import_text = QTextEdit()
        layout.addWidget(self.import_text)

        self.import_subject_box = QComboBox()
        self.import_subject_box.addItems(self.get_subject_list())
        layout.addWidget(self.import_subject_box)

        self.import_btn = QPushButton("导入Markdown")
        self.import_btn.clicked.connect(self.import_markdown)
        layout.addWidget(self.import_btn)

        self.regex_btn = QPushButton("正则导入")
        self.regex_btn.clicked.connect(self.import_regex)
        layout.addWidget(self.regex_btn)

        self.import_tab.setLayout(layout)
        self.tabs.addTab(self.import_tab, "导入")

    # =========================
    # 刷题逻辑
    # =========================
    def start_quiz(self):
        subject = self.subject_box.currentText()
        mode = self.mode_box.currentText()

        self.engine = QuizEngine(
            subject=subject,
            only_wrong=(mode == "错题模式")
        )

        self.answered = False
        self.show_question()

    def show_question(self):
        q = self.engine.current_question()

        if not q:
            self.question_label.setText("没有题目")
            return

        self.question_label.setText(q[2])

        option_map = {
            "A": q[3],
            "B": q[4],
            "C": q[5],
            "D": q[6]
        }

        for opt, btn in self.option_buttons.items():
            btn.setEnabled(True)
            btn.setStyleSheet("")
            btn.setText(f"{opt}. {option_map[opt]}")
            btn.setProperty("answer_key", opt)

    def make_choice(self):
        if not self.engine or self.answered:
            return

        sender = self.sender()
        choice = sender.property("answer_key")

        q = self.engine.current_question()
        correct = q[7]

        self.engine.check_answer(choice)

        for opt, btn in self.option_buttons.items():
            if opt == correct:
                btn.setStyleSheet("background-color: green")
            elif opt == choice:
                btn.setStyleSheet("background-color: red")

        for btn in self.option_buttons.values():
            btn.setEnabled(False)

        self.answered = True

    def next_question(self):
        self.engine.next_question()
        self.show_question()

    def prev_question(self):
        self.engine.prev_question()
        self.show_question()

    # =========================
    # 导入逻辑
    # =========================
    def import_markdown(self):
        content = self.import_text.toPlainText()
        subject = self.import_subject_box.currentText()

        count = self.import_service.import_markdown(content, subject)

        QMessageBox.information(self, "完成", f"导入 {count} 道题")

        self.subject_box.clear()
        self.subject_box.addItems(self.get_subject_list())

    def import_regex(self):
        content = self.import_text.toPlainText()

        from PyQt5.QtWidgets import QInputDialog
        pattern, ok = QInputDialog.getText(self, "正则", "请输入正则")

        if not ok:
            return

        count = self.import_service.import_regex(content, pattern)

        QMessageBox.information(self, "完成", f"导入 {count} 道题")

    # =========================
    # 数据
    # =========================
    def load_subjects(self):
        rows = repository.get_all_questions()
        subjects = set(r[1] for r in rows)
        self.subject_box.addItems(list(subjects))

    def get_subject_list(self):
        rows = repository.get_all_questions()
        return list(set(r[1] for r in rows)) or ["Default"]