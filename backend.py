# backend.py
# Subscriber -> recebe mensagens -> salva no InfluxDB -> detecta anomalias

import json
import time
import threading
from paho.mqtt import client as mqtt
from influxdb_client import InfluxDBClient, Point, WritePrecision
import numpy as np
import joblib

MQTT_BROKER = "127.0.0.1"
MQTT_PORT   = 1883
MQTT_TOPIC  = "smarthealth/+/telemetry"

INFLUX_URL   = "http://127.0.0.1:8086"
INFLUX_TOKEN = "token"
INFLUX_ORG   = "org"
INFLUX_BUCKET = "smarthealth"

MODEL_PATH = "isoforest_model.joblib"

try:
    model = joblib.load(MODEL_PATH)
    print("✅ Modelo carregado")
except:
    model = None
    print("⚠️ Nenhum modelo encontrado — rode train_model.py")

influx = InfluxDBClient(url=INFLUX_URL, token=INFLUX_TOKEN, org=INFLUX_ORG)
write_api = influx.write_api()

# ---------------- PROCESSAMENTO ----------------
def handle_message(data):
    device = data.get("device_id")
    ir     = data.get("ir")
    red    = data.get("red")
    hr     = data.get("hr")
    spo2   = data.get("spo2")
    ts     = int(data.get("ts"))

    point = (
        Point("telemetry")
        .tag("device", device)
        .field("ir", ir)
        .field("red", red)
        .field("hr", hr)
        .field("spo2", spo2)
        .time(ts, WritePrecision.MS)
    )

    try:
        write_api.write(bucket=INFLUX_BUCKET, record=point)
    except Exception as e:
        print("Erro Influx:", e)

    alerts = []

    if hr and (hr > 140 or hr < 40):
        alerts.append(f"HR fora do normal: {hr}")

    if spo2 and spo2 < 90:
        alerts.append(f"SpO2 baixo: {spo2}")

    if model is not None:
        arr = np.array([[ir, red, hr, spo2]])
        pred = model.predict(arr)
        if pred[0] == -1:
            alerts.append("⚠️ Anomalia detectada pelo modelo")

    if alerts:
        print(f"🚨 ALERTA [{device}]: {alerts}")
    else:
        print(f"✅ OK [{device}] — hr={hr}, spo2={spo2}")

# ---------------- MQTT ----------------
def on_connect(client, userdata, flags, rc):
    print("✅ MQTT conectado")
    client.subscribe(MQTT_TOPIC)

def on_message(client, userdata, msg):
    try:
        data = json.loads(msg.payload.decode())
        handle_message(data)
    except:
        print("Erro ao processar mensagem")

def mqtt_loop():
    client = mqtt.Client()
    client.on_connect = on_connect
    client.on_message = on_message
    client.connect(MQTT_BROKER, MQTT_PORT, 60)
    client.loop_forever()

if __name__ == "__main__":
    t = threading.Thread(target=mqtt_loop)
    t.daemon = True
    t.start()

    print("Backend rodando...")
    while True:
        time.sleep(1)
