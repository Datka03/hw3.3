import sys
from PyQt6.QtWidgets import QApplication, QWidget, QLabel, QLineEdit, QPushButton, QVBoxLayout


class MainWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Простое приложение")
        

        self.label = QLabel("Введите текст:")
        self.input = QLineEdit()
        self.button_show = QPushButton("Показать текст")
        self.button_exit = QPushButton("Выход")

        layout = QVBoxLayout()
        layout.addWidget(self.label)
        layout.addWidget(self.input)
        layout.addWidget(self.button_show)
        layout.addWidget(self.button_exit)

        self.setLayout(layout)
        
        self.button_show.clicked.connect(self.show_text)
        self.button_exit.clicked.connect(self.close)

    def show_text(self):
        text = self.input.text()
        self.label.setText(text if text else "Поле ввода")


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()




