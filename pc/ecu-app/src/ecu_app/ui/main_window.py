from PySide6.QtGui import QIcon, QKeySequence
from PySide6.QtWidgets import QMainWindow, QTabWidget

from ecu_app.ui.tabs.dashboard_tab import DashboardTab
from ecu_app.ui.tabs.fuel_maps_tab import FuelMapsTab

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        
        self.setWindowTitle("STM32 ECU Tool")
        self.setFixedSize(1200, 800)

        file_menu = self.menuBar().addMenu("File")
        file_menu.addAction(
            QIcon.fromTheme(QIcon.ThemeIcon.ApplicationExit),
            "Exit",
            QKeySequence.Quit,
            self.close,
        )

        self.tabs = QTabWidget()
        self.setCentralWidget(self.tabs)

        self.dashboard_tab = DashboardTab()
        self.fuel_maps_tab = FuelMapsTab()
        
        self.tabs.addTab(self.dashboard_tab, "Dashboard")
        self.tabs.addTab(self.fuel_maps_tab, "Fuel Maps")

        self.status = self.statusBar()
        self.status.showMessage("ECU Connected: No")
        self.dashboard_tab.ecu_connected.connect(
            lambda connected: self.status.showMessage(
                f"ECU Connected: {'Yes' if connected else 'No'}"
            )
        )