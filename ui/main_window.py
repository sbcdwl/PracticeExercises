from PyQt5.QtWidgets import (
    QMainWindow, QWidget, QVBoxLayout,
    QPushButton, QLabel, QComboBox, QMessageBox, QHBoxLayout
)

from core.quiz_engine import QuizEngine
from db import repository
from services.import_service import ImportService


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("刷题系统")
        self.setGeometry(200, 200, 700, 600)

        self.engine = None
        self.answered = False
        self.import_service = ImportService()

        self.init_ui()

    def init_ui(self):
        central_widget = QWidget()
        self.setCentralWidget(central_widget)

        self.layout = QVBoxLayout()

        # ===== 科目 =====
        self.layout.addWidget(QLabel("选择科目"))

        self.subject_box = QComboBox()
        self.load_subjects()
        self.layout.addWidget(self.subject_box)

        # ===== 模式 =====
        self.layout.addWidget(QLabel("刷题模式"))

        self.mode_box = QComboBox()
        self.mode_box.addItems(["全部题库", "错题模式"])
        self.layout.addWidget(self.mode_box)

        # ===== 开始 =====
        self.start_btn = QPushButton("开始刷题")
        self.start_btn.clicked.connect(self.start_quiz)
        self.layout.addWidget(self.start_btn)

        # ===== 题目 =====
        self.question_label = QLabel("")
        self.layout.addWidget(self.question_label)

        # ===== 统计 =====
        self.stats_label = QLabel("正确率：0% | 进度：0/0")
        self.layout.addWidget(self.stats_label)

        # ===== 选项按钮 =====
        self.option_buttons = {}

        for opt in ["A", "B", "C", "D"]:
            btn = QPushButton(opt)
            btn.clicked.connect(self.make_choice)
            self.option_buttons[opt] = btn
            self.layout.addWidget(btn)

        # ===== 控制 =====
        control_layout = QHBoxLayout()

        self.prev_btn = QPushButton("上一题")
        self.prev_btn.clicked.connect(self.prev_question)
        control_layout.addWidget(self.prev_btn)

        self.next_btn = QPushButton("下一题")
        self.next_btn.clicked.connect(self.next_question)
        control_layout.addWidget(self.next_btn)

        self.clear_wrong_btn = QPushButton("清空错题")
        self.clear_wrong_btn.clicked.connect(self.clear_wrong)
        control_layout.addWidget(self.clear_wrong_btn)

        self.layout.addLayout(control_layout)

        central_widget.setLayout(self.layout)

    # =====================
    # 科目加载
    # =====================
    def load_subjects(self):
        rows = repository.get_all_questions()
        subjects = set(r[1] for r in rows)
        self.subject_box.addItems(list(subjects))

    # =====================
    # 开始刷题
    # =====================
    def start_quiz(self):
        subject = self.subject_box.currentText()
        mode = self.mode_box.currentText()

        self.engine = QuizEngine(
            subject=subject,
            only_wrong=(mode == "错题模式")
        )

        self.answered = False
        self.show_question()

    # =====================
    # 显示题目（核心修复）
    # =====================
    def show_question(self):
        q = self.engine.current_question()

        if not q:
            self.question_label.setText("没有题目")

            for btn in self.option_buttons.values():
                btn.setEnabled(False)

            self.update_stats()
            return

        # 题干
        self.question_label.setText(q[2])

        self.answered = False

        # 选项映射
        option_map = {
            "A": q[3],
            "B": q[4],
            "C": q[5],
            "D": q[6]
        }

        for opt, btn in self.option_buttons.items():
            btn.setEnabled(True)
            btn.setStyleSheet("")

            # ✔ UI显示 + 绑定逻辑值
            btn.setText(f"{opt}. {option_map[opt]}")
            btn.setProperty("answer_key", opt)

        self.update_stats()

    # =====================
    # 答题（最终修复）
    # =====================
    def make_choice(self):
        if not self.engine or self.answered:
            return

        sender = self.sender()

        # ✔ 关键：从绑定属性取值（不是截字符串）
        choice = sender.property("answer_key")

        q = self.engine.current_question()
        correct = q[7]

        result = self.engine.check_answer(choice)

        for opt, btn in self.option_buttons.items():
            if opt == correct:
                btn.setStyleSheet("background-color: green")
            elif opt == choice:
                btn.setStyleSheet("background-color: red")

        for btn in self.option_buttons.values():
            btn.setEnabled(False)

        self.answered = True
        self.update_stats()

        QMessageBox.information(self, "结果", "正确" if result else "错误")

    # =====================
    # 切题
    # =====================
    def next_question(self):
        if self.engine:
            self.engine.next_question()
            self.show_question()

    def prev_question(self):
        if self.engine:
            self.engine.prev_question()
            self.show_question()

    # =====================
    # 清空错题
    # =====================
    def clear_wrong(self):
        rows = repository.get_wrong_questions()
        for r in rows:
            repository.delete_wrong_question(r[1])

        QMessageBox.information(self, "提示", "错题已清空")

    # =====================
    # 统计
    # =====================
    def update_stats(self):
        if not self.engine:
            self.stats_label.setText("正确率：0% | 进度：0/0")
            return

        acc = self.engine.accuracy()
        cur, total = self.engine.progress()

        self.stats_label.setText(f"正确率：{acc}% | 进度：{cur}/{total}")