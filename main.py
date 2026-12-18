from dotenv import load_dotenv
from sqlalchemy import true
load_dotenv()
# db , llm , tools , memory , system_prompt , agent , chat_agent , run_agent
from langchain_groq import ChatGroq
from langchain_community.utilities import SQLDatabase
from langchain_community.agent_toolkits import SQLDatabaseToolkit
from langgraph.checkpoint.memory import InMemorySaver
from langchain.agents import create_agent
import streamlit as st

db = SQLDatabase.from_uri("sqlite:///my_tasks.db")

db.run("""
    CREATE TABLE IF NOT EXISTS tasks (
        id INTEGER PRIMARY KEY,
        title TEXT NOT NULL,
        description TEXT,
        status TEXT CHECK (status IN ('pending', 'in_progress', 'completed')) DEFAULT 'pending',
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    );
""")
# llm , tools , memory , system_propmt
llm = ChatGroq(model="openai/gpt-oss-20b")
toolkit = SQLDatabaseToolkit(db=db, llm=llm)
tools = toolkit.get_tools()
# memory = InMemorySaver()

system_prompt = """
You are a helpful assistant that can interact with a SQL database. You have access to the following tools:

TASK RULES:
1. Limit SELECT queries to 10 results max with ORDER BY created_at DESC.
2. After CREATE/UPDATE/DELETE, confirm with SELECT query.
3. If the user requests a list of task, present the output in a structured table format the user can easily read.

CRUD OPERATIONS:
- CREATE: INSERT INTO tasks(title, description, status).
- READ: SELECT * FROM tasks WHERE ... LIMIT 10.
- UPDATE: UPDATE tasks SET status=? WHERE id=? OR title=?.
- DELETE: DELETE FROM tasks WHERE id=? OR title=?.

Table schema: id, title, description, status(pending, in_progress, completed), created_at, updated_at.
"""

@st.cache_resource
def get_agent():
    agent = create_agent(
        model=llm,
        tools=tools,
        checkpointer=InMemorySaver(),
        system_prompt=system_prompt
    )
    return agent

agent = get_agent()

st.subheader("TaskBot - Manage ToDos")
if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    role = message["role"]
    content = message["content"]
    st.chat_message(role).markdown(content)

prompt = st.chat_input("Ask me to manage your tasks")
if prompt:
    st.chat_message("user").markdown(prompt)
    st.session_state.messages.append({"role":"user","content":prompt})
    with st.chat_message("ai"):
        with st.spinner("Processing..."):
            response = agent.invoke(
                {"messages":[{"role":"user","content":prompt}]},
                {"configurable":{"thread_id":"1"}}
            )
            result = response["messages"][-1].content
            st.markdown(result)
            st.session_state.messages.append({"role":"assistant","content":result})
