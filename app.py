from db.repository import init_db
from ui.main_window import MainWindow
from PyQt5.QtWidgets import QApplication
import sys


if __name__ == "__main__":
    app = QApplication(sys.argv)

    # ✔ 关键：初始化数据库
    init_db()

    window = MainWindow()
    window.show()

    sys.exit(app.exec_())