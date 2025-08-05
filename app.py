import sys
from PyQt5.QtWidgets import QApplication, QWidget, QLabel, QPushButton, QVBoxLayout, QFileDialog, QHBoxLayout
from PyQt5.QtGui import QPixmap
from PyQt5.QtCore import Qt
import os

class IndieDustCleaner(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Indie Dust Cleaner")
        self.setGeometry(100, 100, 800, 400)
        self.layout = QVBoxLayout()
        self.setLayout(self.layout)

        self.select_button = QPushButton("Select Image")
        self.select_button.clicked.connect(self.open_file)
        self.layout.addWidget(self.select_button)

        self.image_layout = QHBoxLayout()
        self.original_label = QLabel("Original Image")
        self.cleaned_label = QLabel("Cleaned Image (Coming Soon)")
        self.image_layout.addWidget(self.original_label)
        self.image_layout.addWidget(self.cleaned_label)
        self.layout.addLayout(self.image_layout)

    def open_file(self):
        path, _ = QFileDialog.getOpenFileName(self, "Select Image", "", "Images (*.png *.jpg *.jpeg *.tif *.tiff)")
        if path:
            self.original_label.setPixmap(QPixmap(path).scaled(400, 400, Qt.KeepAspectRatio))
            self.cleaned_label.setText("AI dust removal coming soon...")

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = IndieDustCleaner()
    window.show()
    sys.exit(app.exec_())
