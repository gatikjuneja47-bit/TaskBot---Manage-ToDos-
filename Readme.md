# TaskBot – AI SQL Task Manager

TaskBot is a conversational To-Do list application powered by an AI SQL Agent. Instead of manually clicking buttons or writing SQL queries, you can manage your tasks using plain English—powered by **Streamlit**, **LangChain**, **LangGraph**, and **Groq**.

## Features
- **Natural Language CRUD:** Create, view, update, and delete tasks just by chatting with the bot.
- **SQLite Persistence:** All tasks are stored locally in `my_tasks.db` with title, description, status (`pending`, `in_progress`, `completed`), and timestamps.
- **Conversational Memory:** Remembers your chat context within a session using LangGraph's `InMemorySaver`.
- **Structured Output:** Displays task lists in clean, readable tables and automatically verifies every change with a follow-up query.

## Tech Stack
- **UI:** Streamlit
- **LLM:** Groq (`llama-3.3-70b-versatile`)
- **Agent Framework:** LangChain (`SQLDatabaseToolkit`) & LangGraph (`InMemorySaver`)
- **Database:** SQLite

## Setup & Usage

1. **Clone the repository:**
   ```bash
   git clone [https://github.com/gatikjuneja47-bit/](https://github.com/gatikjuneja47-bit/)<YOUR-REPO-NAME>.git
   cd <YOUR-REPO-NAME>

## Install Dependencies
   pip install streamlit python-dotenv langchain langchain-community langchain-groq langgraph sqlalchemy
