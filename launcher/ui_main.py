import sys
from PySide6.QtWidgets import (
    QApplication,
    QWidget,
    QVBoxLayout,
    QGridLayout,
    QPushButton
)


class Launcher(QWidget):

    def __init__(self):
        super().__init__()

        self.setWindowTitle("PooLauncher")

        main_layout = QVBoxLayout()

        # grid onde ficarão os apps
        self.grid = QGridLayout()
        main_layout.addLayout(self.grid)

        # botão adicionar
        self.add_button = QPushButton("+")
        self.add_button.setFixedSize(120, 120)

        self.grid.addWidget(self.add_button, 0, 0)

        self.setLayout(main_layout)

        # fullscreen
        self.showFullScreen()


def run():
    app = QApplication(sys.argv)

    app.setStyleSheet("""
    QWidget {
        background-color: #1e1e1e;
        color: white;
    }

    QPushButton {
        background-color: #3a3a3a;
        border-radius: 20px;
        font-size: 32px;
    }

    QPushButton:hover {
        background-color: #4a4a4a;
    }
    """)

    window = Launcher()
    window.show()

    sys.exit(app.exec())