import streamlit as st
from devices import devices, push_firmware_update

st.set_page_config(page_title="Firmware Updates", page_icon="⚙️", layout="centered")
st.title("⚙️ Firmware Updates")
st.markdown("Push firmware updates to your devices from this page.")

for device_name, device in devices.items():
    col1, col2, col3 = st.columns([3,2,2])
    with col1:
        st.write(f"**{device_name}** ({device['type']}) - Firmware: {device['firmware']}")
    with col2:
        st.write(f"Health: {device['health']}")
    with col3:
        if st.button(f"Update {device_name}"):
            push_firmware_update(device_name)
            st.success(f"{device_name} firmware updated to v1.3!")
