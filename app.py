
import streamlit as st

# Page configuration
st.set_page_config(
    page_title="FormPilot AI",
    page_icon="🤖"
)

# Application title
st.title("🤖 FormPilot AI")
st.subheader("Your Smart AI-Powered Form Filling Assistant")

st.write(
    "Hello! Welcome to FormPilot AI. "
    "I can help you organize information for online forms."
)

# Store chat messages
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display previous messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])

# Chat input
user_input = st.chat_input("Tell me what form you want to fill...")

if user_input:
    st.session_state.messages.append({
        "role": "user",
        "content": user_input
    })

    with st.chat_message("user"):
        st.write(user_input)

    response = (
        "Great! I can help you prepare the information "
        "needed for this form. Please tell me what details "
        "you need to enter."
    )

    st.session_state.messages.append({
        "role": "assistant",
        "content": response
    })

    with st.chat_message("assistant"):
        st.write(response)
