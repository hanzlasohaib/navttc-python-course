from PyQt5.QtWidgets import QApplication, QWidget, QLabel, QPushButton, QVBoxLayout

app = QApplication([])

window = QWidget()
window.setWindowTitle("Simple PyQt5 Example")
window.resize(300, 200)

label = QLabel("Hello, welcome to PyQt5!")
button = QPushButton("Click Me")

def on_button_click():
    label.setText("Button Clicked!")
    label.adjustSize()

button.clicked.connect(on_button_click)

layout = QVBoxLayout()
layout.addWidget(label)
layout.addWidget(button)
window.setLayout(layout)

window.show()
app.exec_()
