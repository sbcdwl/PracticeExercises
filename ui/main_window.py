from PyQt5.QtWidgets import (
    QMainWindow, QWidget, QVBoxLayout,
    QPushButton, QLabel, QComboBox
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

        layout = QVBoxLayout()

        # 标题
        self.title_label = QLabel("选择科目")
        layout.addWidget(self.title_label)

        # 科目选择（先写死，后面再动态）
        self.subject_box = QComboBox()
        self.subject_box.addItems(["Python"])
        layout.addWidget(self.subject_box)

        # 开始按钮
        self.start_btn = QPushButton("开始刷题")
        self.start_btn.clicked.connect(self.start_quiz)
        layout.addWidget(self.start_btn)

        # 当前题目显示
        self.question_label = QLabel("")
        layout.addWidget(self.question_label)

        central_widget.setLayout(layout)

    def start_quiz(self):
        subject = self.subject_box.currentText()

        self.engine = QuizEngine(subject=subject)

        q = self.engine.current_question()

        if q:
            self.question_label.setText(q[2])  # stem字段