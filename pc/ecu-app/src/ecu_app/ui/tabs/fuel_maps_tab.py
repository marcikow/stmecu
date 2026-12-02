from PySide6.QtCore import Qt
from PySide6.QtWidgets import QWidget, QVBoxLayout, QLabel


class FuelMapsTab(QWidget):
    def __init__(self):
        super().__init__()
        layout = QVBoxLayout(self)
        label = QLabel(
            "Fuel Maps - placeholder"
        )
        label.setAlignment(Qt.AlignCenter)
        layout.addWidget(label)
