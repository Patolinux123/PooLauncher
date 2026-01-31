import sys
import os
import json

from PySide6.QtWidgets import (
    QApplication,
    QWidget,
    QPushButton,
    QVBoxLayout,
    QListWidget,
    QListWidgetItem,
    QFileDialog
)

from PySide6.QtCore import Qt
from PySide6.QtGui import QIcon

APPS_FILE = "apps.json"

class Launcher(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("PooLauncher")
        self.setWindowIcon(QIcon("icon.ico"))
        self.resize(400, 300)

        # Layout
        self.layout = QVBoxLayout()

        self.list_apps = QListWidget()
        self.btn_add = QPushButton("Adicionar app")
        self.btn_remove = QPushButton("Remover app")


        self.layout.addWidget(self.list_apps)
        self.layout.addWidget(self.btn_add)
        self.layout.addWidget(self.btn_remove)
        self.setLayout(self.layout)

        # Conexões
        self.btn_add.clicked.connect(self.add_app)
        self.list_apps.itemActivated.connect(self.open_app)
        self.btn_remove.clicked.connect(self.remove_app)

        self.btn_remove.setEnabled(False)

        self.list_apps.itemSelectionChanged.connect(
             lambda: self.btn_remove.setEnabled(
                 self.list_apps.currentItem() is not None
    )
)

        # Carregar apps salvos
        self.load_apps()

    # -------------------------
    # Adicionar app
    # -------------------------
    def add_app(self):

        file_path, _ = QFileDialog.getOpenFileName(
            self,
            "Selecionar aplicativo",
            "",
            "Executáveis (*.exe)"
        )

        if not file_path:
            return

        nome = os.path.basename(file_path)

        item = QListWidgetItem(nome)
        item.setData(Qt.UserRole, file_path)

        self.list_apps.addItem(item)
        self.save_apps()

    # -------------------------
    # Abrir app
    # -------------------------
    def open_app(self, item):

        caminho = item.data(Qt.UserRole)

        if caminho and os.path.exists(caminho):
            os.startfile(caminho)

    # -------------------------
    # Salvar apps
    # -------------------------
    def save_apps(self):

        apps = []

        for i in range(self.list_apps.count()):
            item = self.list_apps.item(i)
            apps.append({
                "nome": item.text(),
                "caminho": item.data(Qt.UserRole)
            })

        with open(APPS_FILE, "w") as f:
            json.dump(apps, f, indent=4)

    # -------------------------
    # Carregar apps
    # -------------------------
    def load_apps(self):

        if not os.path.exists(APPS_FILE):
            return

        with open(APPS_FILE, "r", encoding="utf-8") as f:
            apps = json.load(f)

        for app in apps:
            # Compatibilidade com formato antigo (string)
            if isinstance(app, str):
                nome = os.path.basename(app)
                caminho = app
            else:
                nome = app.get("nome")
                caminho = app.get("caminho")

            if not caminho:
                continue

            item = QListWidgetItem(nome)
            item.setData(Qt.UserRole, caminho)
            self.list_apps.addItem(item)

    # -------------------------
    # Remover apps
    # -------------------------

    def remove_app(self):
         
         item = self.list_apps.currentItem()

         if not item:
             return  # nada selecionado

         row = self.list_apps.row(item)
         self.list_apps.takeItem(row)

         self.save_apps()


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = Launcher()
    window.show()
    sys.exit(app.exec())
