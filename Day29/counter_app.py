# Counter for increase, decrease, reset

from PyQt5.QtWidgets import QApplication, QWidget, QLabel, QPushButton, QVBoxLayout

class CounterApp(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Counter App")
        self.setGeometry(300, 300, 300, 300)

        self.count = 0

        self.label = QLabel(f"Count: {self.count}")
        self.increment_button = QPushButton("Increment")
        self.decrement_button = QPushButton("Decrement")
        self.reset_button = QPushButton("Reset")

        self.increment_button.clicked.connect(self.increment_count)
        self.decrement_button.clicked.connect(self.decrement_count)
        self.reset_button.clicked.connect(self.reset_count)

        layout = QVBoxLayout()
        layout.addWidget(self.label)
        layout.addWidget(self.increment_button)
        layout.addWidget(self.decrement_button)
        layout.addWidget(self.reset_button)
        self.setLayout(layout)

    def increment_count(self):
        self.count += 1
        self.label.setText(f"Count: {self.count}")
        self.label.adjustSize()

    def decrement_count(self):
        self.count -= 1
        self.label.setText(f"Count: {self.count}")
        self.label.adjustSize()

    def reset_count(self):
        self.count = 0
        self.label.setText(f"Count: {self.count}")
        self.label.adjustSize()
        
app = QApplication([])
window = CounterApp()
window.show()
app.exec_()