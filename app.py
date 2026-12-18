
import streamlit as st
from google import genai
import os
from dotenv import load_dotenv
load_dotenv()

# Create and reuse Gemini client
@st.cache_resource
def get_client(api_key):
    return genai.Client(api_key=api_key)
    
api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    st.error("Gemini API key not found!")
    st.stop()

client = get_client(api_key)

# Create Gemini chat session
if "chat" not in st.session_state:
    st.session_state.chat = client.chats.create(
        model="gemini-3.1-flash-lite"
    )

st.title("My AI Chatbot")

# Create message history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display previous messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])

# Take user input
question = st.chat_input("Ask me anything...")

if question:

    # Save user message
    st.session_state.messages.append({
        "role": "user",
        "content": question
    })

    with st.chat_message("user"):
        st.write(question)

    # Send question to Gemini with conversation context
    response = st.session_state.chat.send_message(question)
    answer = response.text

    # Save assistant response
    st.session_state.messages.append({
        "role": "assistant",
        "content": answer
    })

    with st.chat_message("assistant"):
        st.write(answer)
