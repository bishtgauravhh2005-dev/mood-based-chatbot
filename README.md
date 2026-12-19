# mood-based-chatbot
# ✨ MoodAI – Mood-Based AI Chatbot

MoodAI is an interactive AI chatbot that allows users to customize the emotional tone of AI-generated responses using dynamic system prompting.

## Features

- 😊 Happy Mode – Cheerful and positive responses.
- 😔 Sad Mode – Emotional and thoughtful responses.
- 🤖 Normal Mode – Clear and professional responses.
- 😂 Funny Mode – Humorous and playful responses.
- Persistent conversation history.
- Modern Streamlit user interface.
- Dynamic personality switching.

## Tech Stack

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| Streamlit | User interface |
| LangChain | LLM integration and message management |
| Groq | LLM inference |
| GPT-OSS-20B | Response generation |
| Python-dotenv | Environment variable management |

## Architecture

User Input → Mood Selection → Dynamic System Prompt → LangChain → Groq LLM → AI Response

## Installation

1. Clone this repository.
2. Create and activate a Python virtual environment.
3. Install dependencies using `pip install -r requirements.txt`.
4. Create a `.env` file and add `GROQ_API_KEY=your_api_key`.
5. Run `streamlit run app.py`.

## Key Concepts

- Dynamic prompt engineering
- Large language model integration
- Conversation history management
- Streamlit session state
- Environment variable security

## Author

Gaurav Bisht

B.Tech CSE (AI & ML)
