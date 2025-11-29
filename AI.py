import streamlit as st
from google import generativeai as genai

# --- PAGE CONFIG ---
st.set_page_config(page_title="Gemini Flash 2.5 Chat", layout="centered")
st.title("🤖 Gemini Flash 2.5 Chat App")

# --- API KEY SETUP ---
API_KEY = "AIzaSyCgqqaLFYTgnz7Ch7y4v3O_Eivwm9q5cvc"

genai.configure(api_key=API_KEY)

# --- CREATE MODEL ---
model = genai.GenerativeModel("gemini-2.5-flash")

# --- SESSION STATE ---
if "messages" not in st.session_state:
    st.session_state.messages = []  # list of {"role": "user"/"assistant", "content": "text"}

if "chat" not in st.session_state:
    # Gemini internal chat object (keeps its own history)
    st.session_state.chat = model.start_chat(history=[])

# --- SHOW PREVIOUS MESSAGES ---
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# --- USER INPUT ---
user_input = st.chat_input("Type your message...")

if user_input:
    # 1) Show + store user message
    st.session_state.messages.append({"role": "user", "content": user_input})
    with st.chat_message("user"):
        st.markdown(user_input)

    # 2) Get model reply
    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            try:
                response = st.session_state.chat.send_message(user_input)
                reply = response.text
            except Exception as e:
                reply = f"Error: {e}"

            st.markdown(reply)

    # 3) Store assistant reply
    st.session_state.messages.append({"role": "assistant", "content": reply})