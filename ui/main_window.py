from PyQt5.QtWidgets import (
    QMainWindow, QWidget, QVBoxLayout,
    QPushButton, QLabel, QComboBox,
    QMessageBox, QHBoxLayout,
    QTabWidget, QFileDialog, QToolBar, QAction
)

from core.quiz_engine import QuizEngine
from db import repository
from importers.file_importer import FileImporter


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("刷题系统 Pro")
        self.setGeometry(200, 200, 800, 600)

        self.engine = None
        self.answered = False
        self.file_path = None

        self.init_toolbar()

        self.tabs = QTabWidget()
        self.setCentralWidget(self.tabs)

        self.init_quiz_tab()
        self.init_import_tab()

    # =========================
    # 工具栏
    # =========================
    def init_toolbar(self):
        toolbar = QToolBar("工具栏")
        self.addToolBar(toolbar)

        reset_action = QAction("清空数据库", self)
        reset_action.triggered.connect(self.reset_database)

        toolbar.addAction(reset_action)

    # =========================
    # 清空数据库（修复版）
    # =========================
    def reset_database(self):
        reply = QMessageBox.question(
            self,
            "危险操作确认",
            "确定要清空所有题库数据吗？该操作不可恢复！",
            QMessageBox.Yes | QMessageBox.No
        )

        if reply == QMessageBox.Yes:
            repository.clear_all()

            QMessageBox.information(self, "完成", "数据库已清空")

            self.subject_box.clear()
            self.subject_box.addItems(self.get_subject_list())

    # =========================
    # 刷题TAB
    # =========================
    def init_quiz_tab(self):
        self.quiz_tab = QWidget()
        layout = QVBoxLayout()

        layout.addWidget(QLabel("选择科目"))

        self.subject_box = QComboBox()
        self.load_subjects()
        layout.addWidget(self.subject_box)

        layout.addWidget(QLabel("刷题模式"))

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
    # 导入TAB
    # =========================
    def init_import_tab(self):
        self.import_tab = QWidget()
        layout = QVBoxLayout()

        self.file_label = QLabel("未选择文件")
        layout.addWidget(self.file_label)

        self.select_file_btn = QPushButton("选择题库文件")
        self.select_file_btn.clicked.connect(self.select_file)
        layout.addWidget(self.select_file_btn)

        layout.addWidget(QLabel("选择科目"))

        self.import_subject_box = QComboBox()
        self.import_subject_box.addItems(self.get_subject_list())
        layout.addWidget(self.import_subject_box)

        self.import_btn = QPushButton("开始导入")
        self.import_btn.clicked.connect(self.import_file)
        layout.addWidget(self.import_btn)

        self.import_tab.setLayout(layout)
        self.tabs.addTab(self.import_tab, "导入")

    # =========================
    # 文件选择
    # =========================
    def select_file(self):
        file_path, _ = QFileDialog.getOpenFileName(
            self,
            "选择题库文件",
            "",
            "Text Files (*.txt *.md)"
        )

        if file_path:
            self.file_path = file_path
            self.file_label.setText(file_path)

    # =========================
    # 文件导入
    # =========================
    def import_file(self):
        if not self.file_path:
            QMessageBox.warning(self, "错误", "请先选择文件")
            return

        subject = self.import_subject_box.currentText()

        importer = FileImporter(subject)

        count = importer.import_file(self.file_path)

        QMessageBox.information(self, "完成", f"导入 {count} 道题")

        self.subject_box.clear()
        self.subject_box.addItems(self.get_subject_list())

        self.import_subject_box.clear()
        self.import_subject_box.addItems(self.get_subject_list())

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
            self.update_stats()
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

        self.update_stats()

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

        self.update_stats()

    def next_question(self):
        if self.engine:
            self.engine.next_question()
            self.answered = False
            self.show_question()

    def prev_question(self):
        if self.engine:
            self.engine.prev_question()
            self.answered = False
            self.show_question()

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

    # =========================
    # 统计（修复关键点）
    # =========================
    def update_stats(self):
        if not self.engine:
            self.stats_label.setText("正确率：0% | 进度：0/0")
            return

        acc = self.engine.accuracy()
        cur, total = self.engine.progress()

        self.stats_label.setText(f"正确率：{acc}% | 进度：{cur}/{total}")