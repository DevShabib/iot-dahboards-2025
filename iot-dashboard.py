import streamlit as st
import random
import time
from datetime import datetime

# --------------------------
# Simulated IoT Devices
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

# --------------------------
# Status Options
# --------------------------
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

# --------------------------
# Logs
# --------------------------
logs = []

# --------------------------
# Functions
# --------------------------
def update_device_state():
    """Randomly update device state and generate anomalies."""
    device_name = random.choice(list(devices.keys()))
    device = devices[device_name]
    status_type = device["type"]

    # Update status
    if callable(status_options[status_type]):
        device["status"] = status_options[status_type]()
    else:
        device["status"] = random.choice(status_options[status_type])

    # Randomly simulate anomalies
    device["anomaly"] = random.choices([True, False], weights=[0.1, 0.9])[0]

    # Randomly simulate device offline
    if random.random() < 0.05:
        device["health"] = "OFFLINE"
        device["anomaly"] = True
    else:
        device["health"] = "ONLINE"

    # Update timestamp
    device["last_update"] = datetime.now().strftime("%H:%M:%S")

    # Add to logs
    logs.append({
        "timestamp": device["last_update"],
        "device": device_name,
        "status": device["status"],
        "health": device["health"],
        "anomaly": device["anomaly"]
    })


def push_firmware_update(device_name):
    """Simulate secure firmware update."""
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


# --------------------------
# Streamlit UI
# --------------------------
st.set_page_config(page_title="IoT Security Dashboard", page_icon="🔒", layout="wide")
st.title("🔒 IoT Security Monitoring Dashboard")
st.markdown("Simulated IoT security platform prototype — monitors devices, detects anomalies, and manages firmware updates.")

# Sidebar settings
refresh_rate = st.sidebar.slider("⏱ Refresh every (seconds)", 1, 10, 2)
st.sidebar.markdown("### Firmware Updates")
for device_name in devices.keys():
    if st.sidebar.button(f"Update {device_name}"):
        push_firmware_update(device_name)
        st.sidebar.success(f"{device_name} firmware updated!")

# Main dashboard placeholder
placeholder = st.empty()

while True:
    update_device_state()

    table_data = []
    for name, data in devices.items():
        table_data.append({
            "Device": name,
            "Type": data["type"],
            "Status": data["status"],
            "Health": data["health"],
            "Firmware": data["firmware"],
            "Purpose": data["purpose"],
            "Anomaly": "⚠️" if data["anomaly"] else "OK",
            "Last Update": data.get("last_update", datetime.now().strftime("%H:%M:%S"))
        })

    # Display dashboard
    with placeholder.container():
        st.subheader("📊 Devices Status")
        st.table(table_data)

        st.subheader("🚨 Recent Alerts")
        recent_alerts = [log for log in logs if log.get("anomaly")]
        if recent_alerts:
            st.table(recent_alerts[-10:])  # show last 10 anomalies
        else:
            st.write("No alerts detected.")

    time.sleep(refresh_rate)
