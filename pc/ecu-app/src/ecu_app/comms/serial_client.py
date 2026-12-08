from dataclasses import dataclass
import threading
from typing import Optional

import serial
import serial.tools.list_ports


@dataclass
class TelemetryFrame:
    rpm: int = 0
    map_val: float = 0.0
    tps: float = 0.0
    bottom_temp: float = 0.0
    head_temp: float = 0.0
    voltage: float = 0.0


def list_serial_ports() -> list[tuple[str, str]]:
    ports = serial.tools.list_ports.comports()
    return [(p.device, p.description) for p in ports]


def parse_telemetry_line(line: str) -> Optional[TelemetryFrame]:
    line = line.strip()
    if not line.startswith("TELEM,"):
        return None

    fields: dict[str, str] = {}
    for part in line.split(",")[1:]:
        if "=" not in part:
            continue
        key, value = part.split("=", 1)
        fields[key.strip()] = value.strip()

    try:
        return TelemetryFrame(
            rpm=int(fields.get("RPM", "0")),
            map_val=float(fields.get("MAP", "0.0")),
            tps=float(fields.get("TPS", "0.0")),
            bottom_temp=float(fields.get("BT", "0.0")),
            head_temp=float(fields.get("HT", "0.0")),
            voltage=float(fields.get("V", "0.0")),
        )
    except ValueError:
        return None


class EcuSerialClient:
    def __init__(self) -> None:
        self._ser: Optional[serial.Serial] = None
        self._thread: Optional[threading.Thread] = None
        self._running: bool = False
        self._lock = threading.Lock()
        self._latest_frame: Optional[TelemetryFrame] = None
        self._last_error: Optional[str] = None

    def is_connected(self) -> bool:
        return self._running and self._ser is not None and self._ser.is_open

    def last_error(self) -> Optional[str]:
        with self._lock:
            return self._last_error

    def connect(self, port: str, baudrate: int = 115200) -> None:
        self.disconnect()
        with self._lock:
            self._latest_frame = None
            self._last_error = None

        self._ser = serial.Serial(port=port, baudrate=baudrate, timeout=0.5)
        self._running = True
        self._thread = threading.Thread(target=self._reader_loop, daemon=True)
        self._thread.start()

    def disconnect(self) -> None:
        self._running = False
        if self._thread is not None:
            self._thread.join(timeout=1.0)
            self._thread = None
        if self._ser is not None:
            try:
                self._ser.close()
            finally:
                self._ser = None

    def _reader_loop(self) -> None:
        while self._running and self._ser is not None:
            try:
                raw_line = self._ser.readline()
            except serial.SerialException as exc:
                with self._lock:
                    self._last_error = str(exc)
                self._running = False
                break

            if not raw_line:
                continue

            line = raw_line.decode("ascii", errors="ignore")
            frame = parse_telemetry_line(line)
            if frame is not None:
                with self._lock:
                    self._latest_frame = frame

    def poll(self) -> Optional[TelemetryFrame]:
        with self._lock:
            frame = self._latest_frame
            self._latest_frame = None
            return frame