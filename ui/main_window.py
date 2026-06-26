from PyQt5.QtWidgets import (
    QMainWindow, QWidget, QVBoxLayout,
    QPushButton, QLabel, QComboBox, QMessageBox, QHBoxLayout
)

from core.quiz_engine import QuizEngine


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("刷题系统")
        self.setGeometry(200, 200, 600, 400)

        self.engine = None

        self.init_ui()

    def init_ui(self):
        central_widget = QWidget()
        self.setCentralWidget(central_widget)

        self.layout = QVBoxLayout()

        self.title_label = QLabel("选择科目")
        self.layout.addWidget(self.title_label)

        self.subject_box = QComboBox()
        self.subject_box.addItems(["Python"])
        self.layout.addWidget(self.subject_box)

        self.start_btn = QPushButton("开始刷题")
        self.start_btn.clicked.connect(self.start_quiz)
        self.layout.addWidget(self.start_btn)

        self.question_label = QLabel("")
        self.layout.addWidget(self.question_label)

        # ===== 选项按钮 =====
        self.option_buttons = {}

        for opt in ["A", "B", "C", "D"]:
            btn = QPushButton(opt)
            btn.clicked.connect(self.make_choice)
            self.option_buttons[opt] = btn
            self.layout.addWidget(btn)

        # ===== 控制按钮 =====
        control_layout = QHBoxLayout()

        self.prev_btn = QPushButton("上一题")
        self.prev_btn.clicked.connect(self.prev_question)
        control_layout.addWidget(self.prev_btn)

        self.next_btn = QPushButton("下一题")
        self.next_btn.clicked.connect(self.next_question)
        control_layout.addWidget(self.next_btn)

        self.layout.addLayout(control_layout)

        central_widget.setLayout(self.layout)

    def start_quiz(self):
        subject = self.subject_box.currentText()
        self.engine = QuizEngine(subject=subject)
        self.show_question()

    def show_question(self):
        q = self.engine.current_question()

        if not q:
            self.question_label.setText("没有题目")
            return

        self.question_label.setText(q[2])

        # 重置按钮颜色
        for btn in self.option_buttons.values():
            btn.setStyleSheet("")

    def make_choice(self):
        if not self.engine:
            return

        sender = self.sender()
        choice = sender.text()

        result = self.engine.check_answer(choice)

        q = self.engine.current_question()
        correct = q[7]

        # 显示正确/错误颜色
        for opt, btn in self.option_buttons.items():
            if opt == correct:
                btn.setStyleSheet("background-color: green")
            elif opt == choice:
                btn.setStyleSheet("background-color: red")

        if not result:
            QMessageBox.information(self, "结果", "回答错误")
        else:
            QMessageBox.information(self, "结果", "回答正确")

    def next_question(self):
        if self.engine:
            self.engine.next_question()
            self.show_question()

    def prev_question(self):
        if self.engine:
            self.engine.prev_question()
            self.show_question()