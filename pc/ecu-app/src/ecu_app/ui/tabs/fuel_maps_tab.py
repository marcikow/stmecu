from PySide6.QtCore import Qt
from PySide6.QtGui import QColor
from PySide6.QtWidgets import (
    QComboBox,
    QHBoxLayout,
    QHeaderView,
    QLabel,
    QTableWidget,
    QTableWidgetItem,
    QVBoxLayout,
    QWidget,
)

from ecu_app.core.profiles_load import load_profiles



class FuelMapsTab(QWidget):
    def __init__(self):
        super().__init__()
        self.profiles_data = load_profiles()
        
        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(10, 10, 10, 10)
        main_layout.setSpacing(10)
        

        top_bar = QHBoxLayout()
        title = QLabel("Fuel Maps")
        top_bar.addWidget(title)
        top_bar.addStretch()
        
        top_bar.addWidget(QLabel("Profile:"))
        self.profile_combo = QComboBox()
        self.profile_combo.addItems(self.profiles_data['profiles'].keys())
        
        self.profile_combo.currentTextChanged.connect(self.load_profile_map)
        
        top_bar.addWidget(self.profile_combo)

        main_layout.addLayout(top_bar)


        self.table = QTableWidget()
        self.table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        self.table.verticalHeader().setSectionResizeMode(QHeaderView.Stretch)
        main_layout.addWidget(self.table, 1)

        self.load_profile_map("default")

    def load_profile_map(self, profile_key: str):
        profile = self.profiles_data["profiles"][profile_key]
        fuel_map = profile["maps"]["fuel"]

        rpm_bins = fuel_map["axes"]["RPM"]
        tps_bins = fuel_map["axes"]["TPS"]

        values = fuel_map["values"]

        self.table.setRowCount(len(tps_bins))
        self.table.setColumnCount(len(rpm_bins))

        self.table.setHorizontalHeaderLabels([f"{rpm} RPM" for rpm in rpm_bins])
        self.table.setVerticalHeaderLabels([f"{tps}%" for tps in tps_bins])

        for row_inx, row_values in enumerate(values):
            for col_inx, value in enumerate(row_values):
                item = QTableWidgetItem(f"{value:.2f} ms")
                item.setTextAlignment(Qt.AlignCenter)
                item.setBackground(self._cell_clor(value))
                self.table.setItem(row_inx, col_inx, item)

    def _cell_clor(self, ms_value: float) -> QColor:
        ratio = max(0.0, min(1.0, (ms_value - 1.0) / 2.0))
        red = int(45 + ratio * 180)
        green = int(150 - ratio * 55)
        blue = int(200 - ratio * 150)
        return QColor(red, green, blue, 90)
