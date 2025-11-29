import streamlit as st
import socket
import os
import io
import time
import plotly.graph_objects as go

st.set_page_config(page_title="File Transfer Dashboard", page_icon="📁", layout="centered")

st.title("📡 File Transfer Dashboard")
mode = st.radio("Choose Mode", ["Send File", "Receive File"])

if mode == "Receive File":

    port = st.number_input("Port", value=5001)
    save_path = st.text_input("Save file as", value="received_file.bin")

    if st.button("Start Receiver"):
        s = socket.socket()
        s.bind(('0.0.0.0', port))
        s.listen(1)

        st.write("🕐 Waiting for connection...")
        conn, addr = s.accept()
        st.success(f"Connected to {addr}")


        file_size = 0
        with open(save_path, 'wb') as f:
            data = conn.recv(1024)
            while data:
                f.write(data)
                file_size += len(data)
                data = conn.recv(1024)
                progress = min(1.0, file_size / (1024 * 1024))  # fake scale
                st.progress(progress)
        conn.close()
        st.success("✅ File received successfully!")
        st.metric("File size (approx.)", f"{file_size/1024:.2f} KB")

        fig = go.Figure(go.Indicator(
            mode="gauge+number",
            value=file_size / 1024,
            title={'text': "Transfer Volume (KB)"},
            gauge={'axis': {'range': [None, 1024]},
                   'bar': {'color': "green"}}
        ))
        st.plotly_chart(fig)

# --- Sender ---
else:
    host = st.text_input("Receiver IP", value="127.0.0.1")
    port = st.number_input("Port", value=5001)
    file_path = st.file_uploader("Select a file")

    if file_path and st.button("Send File"):
        s = socket.socket()
        s.connect((host, port))

        # Read uploaded file into memory and stream it in chunks
        file_bytes = file_path.read()
        size = len(file_bytes)
        prog = st.progress(0)
        sent = 0

        buf = io.BytesIO(file_bytes)
        while True:
            chunk = buf.read(1024)
            if not chunk:
                break
            s.send(chunk)
            sent += len(chunk)
            if size > 0:
                prog.progress(min(sent / size, 1.0))

        s.close()

        st.success("📤 File sent successfully!")
        st.metric("Sent", f"{sent/1024:.2f} KB")

        # Animated gauge
        fig = go.Figure(go.Indicator(
            mode="gauge+number+delta",
            value=(sent/size)*100,
            delta={'reference': 100},
            gauge={
                'axis': {'range': [None, 100]},
                'bar': {'color': "lightblue"},
                'steps': [
                    {'range': [0, 50], 'color': 'lightgray'},
                    {'range': [50, 100], 'color': 'gray'}
                ]
            },
            title={'text': "Transfer Completion %"}
        ))
        st.plotly_chart(fig)

