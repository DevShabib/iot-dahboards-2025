import random
from datetime import datetime

# --------------------------
# Devices
# --------------------------
devices = {
    "door_sensor_01": {"type": "Door Sensor", "status": "CLOSED", "purpose": "Entry points monitoring", "health": "ONLINE", "firmware": "v1.0", "anomaly": False},
    "motion_sensor_01": {"type": "Motion Sensor", "status": "NO_MOTION", "purpose": "Detect movement & anomalies", "health": "ONLINE", "firmware": "v1.2", "anomaly": False},
    "rfid_reader_01": {"type": "RFID Reader", "status": "Authorized", "purpose": "Access control", "health": "ONLINE", "firmware": "v1.0", "anomaly": False},
    "window_sensor_01": {"type": "Window Sensor", "status": "CLOSED", "purpose": "Perimeter monitoring", "health": "ONLINE", "firmware": "v0.9", "anomaly": False},
    "tamper_sensor_01": {"type": "Tamper Sensor", "status": "NORMAL", "purpose": "Detect physical tampering", "health": "ONLINE", "firmware": "v1.0", "anomaly": False},
    "vibration_sensor_01": {"type": "Vibration Sensor", "status": "NORMAL", "purpose": "Detect forced entry", "health": "ONLINE", "firmware": "v1.1", "anomaly": False},
    "smoke_fire_01": {"type": "Smoke / Fire", "status": "CLEAR", "purpose": "Safety monitoring", "health": "ONLINE", "firmware": "v1.0", "anomaly": False},
    "temperature_sensor_01": {"type": "Temperature", "status": "22 °C", "purpose": "Environmental monitoring", "health": "ONLINE", "firmware": "v1.0", "anomaly": False},
    "device_health_01": {"type": "Device Health", "status": "ONLINE", "purpose": "System integrity", "health": "ONLINE", "firmware": "v1.0", "anomaly": False},
}

# Status Options
status_options = {
    "Door Sensor": ["OPEN", "CLOSED"],
    "Motion Sensor": ["MOTION", "NO_MOTION"],
    "RFID Reader": ["Authorized", "Denied"],
    "Window Sensor": ["OPEN", "CLOSED"],
    "Tamper Sensor": ["TAMPER", "NORMAL"],
    "Vibration Sensor": ["SHOCK", "NORMAL"],
    "Smoke / Fire": ["SMOKE", "CLEAR"],
    "Temperature": lambda: f"{random.randint(18, 30)} °C",
    "Device Health": ["ONLINE", "OFFLINE"],
}

# Logs
logs = []

# --------------------------
# Functions
# --------------------------
def update_device_state():
    device_name = random.choice(list(devices.keys()))
    device = devices[device_name]
    status_type = device["type"]

    if callable(status_options[status_type]):
        device["status"] = status_options[status_type]()
    else:
        device["status"] = random.choice(status_options[status_type])

    device["anomaly"] = random.choices([True, False], weights=[0.1, 0.9])[0]
    if random.random() < 0.05:
        device["health"] = "OFFLINE"
        device["anomaly"] = True
    else:
        device["health"] = "ONLINE"

    device["last_update"] = datetime.now().strftime("%H:%M:%S")

    logs.append({
        "timestamp": device["last_update"],
        "device": device_name,
        "status": device["status"],
        "health": device["health"],
        "anomaly": device["anomaly"]
    })


def push_firmware_update(device_name):
    devices[device_name]["firmware"] = "v1.3"
    devices[device_name]["anomaly"] = False
    devices[device_name]["health"] = "ONLINE"
    logs.append({
        "timestamp": datetime.now().strftime("%H:%M:%S"),
        "device": device_name,
        "status": devices[device_name]["status"],
        "health": devices[device_name]["health"],
        "anomaly": False,
        "event": "Firmware updated to v1.3"
    })
