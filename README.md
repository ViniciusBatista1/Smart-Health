# SmartHealth Project — ESP32 + MAX30102 + IoT + IA

## ✅ Estrutura
- SmartHealth_ESP32_MAX30102.ino — Firmware ESP32
- backend.py — Backend MQTT + InfluxDB + Anomalias
- train_model.py — Treinamento IsolationForest
- dataset_sample.csv — Exemploooo

## ✅ Passoss

### 1️⃣ Subir firmware para o ESP32
- Abra o .ino no Arduino IDE
- Instale:
  - PubSubClient
  - SparkFun MAX3010x
- Ajuste Wi-Fi e MQTT

### 2️⃣ Rodar backend
pip install paho-mqtt influxdb-client scikit-learn pandas joblib
python backend.py

### 3️⃣ Treinar modelo


### 4️⃣ Visualização
Use Grafana + InfluxDB para gráficos em tempo real.

### ✅ Pronto para apresentação no TCC!
