from PySide6.QtCore import Qt, Signal
from PySide6.QtWidgets import QHBoxLayout, QVBoxLayout, QWidget, QLabel, QPushButton, QGroupBox


class DashboardTab(QWidget):

    ecu_connected = Signal(bool)
    
    def __init__(self):
        super().__init__()
        self.ecu_connected.emit(False)

        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(15, 15, 15, 15)
        main_layout.setSpacing(10)

        title_label = QLabel("STM32 ECU Tool")
        #title.setAlignment(Qt.AlignCenter)
        main_layout.addWidget(title_label)

        h_layout = QHBoxLayout()
        h_layout.setSpacing((10))
        main_layout.addLayout(h_layout, 1)

        left_box = QGroupBox("ECU Status")
        left_layout = QVBoxLayout(left_box)
        left_layout.setSpacing(10)
        h_layout.addWidget(left_box, 1)

        self.conn_label = QLabel("ECU Connection: Disconnected")
        self.conn_label.setAlignment(Qt.AlignCenter)
        left_layout.addWidget(self.conn_label)

        self.transp_label = QLabel("Transport Layer: Not initialized")
        self.transp_label.setAlignment(Qt.AlignCenter)
        left_layout.addWidget(self.transp_label)

        connect_button = QPushButton("Connect ECU")
        connect_button.clicked.connect(self.connect_to_ecu)
        left_layout.addWidget(connect_button)

        disconnect_button = QPushButton("Disconnect ECU")
        disconnect_button.clicked.connect(self.disconnect_from_ecu)
        left_layout.addWidget(disconnect_button)

        left_layout.addStretch()

        right_box = QGroupBox("LIVE DATA")
        right_layout = QVBoxLayout(right_box)
        right_layout.setSpacing(10)
        h_layout.addWidget(right_box, 3)

        self.rpm_label = QLabel("RPM: ---")
        self.map_label = QLabel("MAP: ---")
        self.tps_label = QLabel("TPS: ---")
        self.bottom_temp_label = QLabel("Bottom Temperature: ---")
        self.head_temp_label = QLabel("Head Temperature: ---")

        # Set alignment for all labels
        for label in [self.rpm_label, self.map_label, self.tps_label, 
                     self.bottom_temp_label, self.head_temp_label]:
            label.setAlignment(Qt.AlignCenter)
            right_layout.addWidget(label)

        right_layout.addStretch()

    
    def connect_to_ecu(self):
        # TODO: Implement ECU connection logic
        self.ecu_connected.emit(True)
        self.conn_label.setText("ECU Connection: Connected")
        self.connection_changed.emit(True)

    def disconnect_from_ecu(self):
        # TODO: Implement ECU disconnection logic
        self.ecu_connected.emit(False)
        self.conn_label.setText("ECU Connection: Disconnected")
        self.connection_changed.emit(False)
