# STM32 ECU UART Telemetry Protocol (115200 8N1)

Każda ramka kończy się znakiem nowej linii \r\n (CRLF).
Format kluczy rozdzielonych przecinkiem:

`TELEM,RPM=<int>,MAP=<float>,TPS=<float>,BT=<float>,HT=<float>\r\n`

- `RPM` – prędkość obrotowa [obr/min]
- `MAP` – ciśnienie w kolektorze [kPa]
- `TPS` – położenie przepustnicy [%]
- `BT`  – temperatura bloku silnika (Bottom Temp) [°C]
- `HT`  – temperatura głowicy (Head Temp) [°C]