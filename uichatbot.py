
import streamlit as st
from dotenv import load_dotenv
from langchain.chat_models import init_chat_model
from langchain_core.messages import AIMessage, SystemMessage, HumanMessage

load_dotenv()

st.set_page_config(
    page_title="MoodAI",
    page_icon="✨",
    layout="centered"
)

model = init_chat_model("groq:openai/gpt-oss-20b")

# Custom UI styling
st.markdown("""
<style>

.stApp {
    background: linear-gradient(135deg, #0f172a, #1e1b4b);
    color: white;
}

.main-title {
    text-align: center;
    font-size: 55px;
    font-weight: 800;
    color: #a78bfa;
}

.subtitle {
    text-align: center;
    color: #94a3b8;
    font-size: 18px;
    margin-bottom: 30px;
}

[data-testid="stChatMessage"] {
    background-color: #1e293b;
    border-radius: 18px;
    padding: 15px;
    margin-bottom: 10px;
    border: 1px solid #334155;
}

[data-testid="stChatInput"] {
    border-radius: 20px;
}

</style>
""", unsafe_allow_html=True)

# Heading
st.markdown(
    '<div class="main-title">✦ MoodAI</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">Your conversation, your vibe.</div>',
    unsafe_allow_html=True
)

# AI moods
moods = {
    "😊 Happy": "You are a happy AI agent. Respond cheerfully and positively.",

    "😔 Sad": "You are a sad AI agent. Respond in a thoughtful and melancholic tone.",

    "🤖 Normal": "You are a helpful AI agent. Give clear and accurate responses.",

    "😂 Funny": "You are a funny AI agent. Respond with humor and jokes."
}

# Visible mood selection
st.markdown("### How would you like your AI to respond?")

selected_mood = st.segmented_control(
    "Choose your AI mood",
    options=list(moods.keys()),
    default="🤖 Normal",
    selection_mode="single",
    label_visibility="collapsed"
)

# Handle deselection
if selected_mood is None:
    selected_mood = "🤖 Normal"

st.caption(f"Active mood: {selected_mood}")

st.divider()

# Initialize conversation history
if "messages" not in st.session_state:
    st.session_state.messages = [
        SystemMessage(content=moods[selected_mood])
    ]

# Update AI mood
st.session_state.messages[0] = SystemMessage(
    content=moods[selected_mood]
)

# Welcome message
if len(st.session_state.messages) == 1:
    st.markdown("### 👋 Welcome to MoodAI!")
    st.write(
        "Select a mood above and start your conversation."
    )

# Display previous messages
for message in st.session_state.messages:

    if isinstance(message, HumanMessage):
        with st.chat_message("user"):
            st.markdown(message.content)

    elif isinstance(message, AIMessage):
        with st.chat_message("assistant"):
            st.markdown(message.content)

# User input
prompt = st.chat_input("Ask me anything...")

if prompt:

    st.session_state.messages.append(
        HumanMessage(content=prompt)
    )

    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):

        with st.spinner("Thinking..."):
            response = model.invoke(
                st.session_state.messages
            )

        st.markdown(response.content)

    st.session_state.messages.append(
        AIMessage(content=response.content)
    )
