import sys
from PySide6 import QtCore
from PySide6.QtCore import QSize, Qt
from PySide6.QtWidgets import (
    QApplication,
    QWidget,
    QVBoxLayout,
    QHBoxLayout,
    QPushButton,
    QFileDialog,
    QLabel,
    QMainWindow
)

class MainWindow(QMainWindow):
    def __init__(self):
      super().__init__()

      self.setWindowTitle("Dark Souls Offline")
      self.setFixedSize(QSize(450, 280))

      # Elements
      self.label = QLabel("No file selected", alignment=QtCore.Qt.AlignCenter)

      browse_button = QPushButton("Browse File")
      browse_button.clicked.connect(self.open_file_dialog)

      online_button = QPushButton("Make Online")
      offline_button = QPushButton("Make Offline")

      # General layout
      layoutHorizontal = QHBoxLayout()
      layoutVertical = QVBoxLayout()

      layoutVertical.addWidget(self.label)
      layoutVertical.addWidget(browse_button)
      layoutHorizontal.addWidget(online_button)
      layoutHorizontal.addWidget(offline_button)

      layoutVertical.addLayout(layoutHorizontal)

      container = QWidget()
      container.setLayout(layoutVertical)

      self.setCentralWidget(container)

    def open_file_dialog(self):
      file_path, _ = QFileDialog.getOpenFileName(
          self,
          "Select your darksouls*.exe",
          "/home",
          "Executables (*.exe)"
      )

      if file_path:
          self.label.setText(f"Selected: {file_path}")
      else:
          self.label.setText("No file selected")

app = QApplication(sys.argv)
window = MainWindow()
window.show()
sys.exit(app.exec())
