import streamlit as st
from crewai import Agent, Task, Crew
from langchain_groq import ChatGroq

# Set up Streamlit page configuration
st.set_page_config(page_title="Coding Assistant for Kids", layout="wide")

# Inject CSS and JS into the app
def inject_static_files():
    # CSS
    with open("static/css/style.css") as css_file:
        st.markdown(f"<style>{css_file.read()}</style>", unsafe_allow_html=True)

    # JavaScript
    with open("static/js/main.js") as js_file:
        st.markdown(f"<script>{js_file.read()}</script>", unsafe_allow_html=True)

# Initialize the LLM for the Assistant
def initialize_agent(level):
    llm = ChatGroq(
        groq_api_key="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",
        model_name="llama3-70b-8192",
    )
    role_description = (
        f"Provide coding guidance for {level} level."
        if level != "autism"
        else "Provide simple, structured, and engaging coding guidance for children on the autism spectrum."
    )
    backstory_description = (
        f"You are a coding assistant focused on helping children learn coding at the {level} level."
        if level != "autism"
        else "You are a coding assistant specializing in providing support to children on the autism spectrum, ensuring answers are easy to understand, well-structured, and engaging."
    )

    agent = Agent(
        role=f"Coding Assistant ({level.capitalize()})",
        goal=role_description,
        backstory=backstory_description,
        verbose=True,
        llm=llm,
    )
    return agent

# Function to process a question using the agent
def process_question_with_agent(question, level):
    agent = initialize_agent(level)
    task_description = (
        f"Provide coding guidance for {level} level on: '{question}'"
        if level != "autism"
        else f"Provide an autism-friendly coding explanation for: '{question}'"
    )
    advice_task = Task(
        description=task_description,
        agent=agent,
        human_input=False,
        expected_output="Coding advice and insights",
    )
    crew = Crew(agents=[agent], tasks=[advice_task], verbose=2)
    result = crew.kickoff()
    return result

# Main App
def app():
    # Inject external CSS for custom styling
    with open("static/css/style.css") as f:
        st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

    st.title("🤖 Kids Coding Assistant")

    # Sidebar for managing chat sessions
    with st.sidebar:
        st.sidebar.title("Chat Sessions")

        # Initialize session state for chat history
        if "history" not in st.session_state:
            st.session_state.history = []
        if "current_chat" not in st.session_state:
            st.session_state.current_chat = None

        # Add new chat session
        if st.sidebar.button("Start New Chat"):
            new_chat_id = f"Chat {len(st.session_state.history) + 1}"
            st.session_state.history.append({"id": new_chat_id, "level": None, "messages": []})
            st.session_state.current_chat = new_chat_id

        # Display list of chat sessions
        for chat in st.session_state.history:
            if st.sidebar.button(chat["id"]):
                st.session_state.current_chat = chat["id"]

    # Get the current chat session
    current_chat = next((chat for chat in st.session_state.history if chat["id"] == st.session_state.current_chat), None)

    if not current_chat:
        st.warning("No chat selected. Start a new chat or select an existing one.")
        return

    # Sidebar for selecting coding level
    with st.sidebar:
        st.subheader("Select Coding Level")
        current_chat["level"] = st.selectbox(
            "Choose your coding level:",
            ["beginner", "intermediate", "advanced", "autism"],
            index=0 if current_chat["level"] is None else ["beginner", "intermediate", "advanced", "autism"].index(current_chat["level"]),
            key=f"{current_chat['id']}_level",
        )

    # Chat message storage
    messages = current_chat["messages"]

    # Display chat messages
    for message in messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    # Chat input
    if prompt := st.chat_input("Ask your coding question:"):
        # Display user message
        st.chat_message("user").markdown(prompt)
        messages.append({"role": "user", "content": prompt})

        # Get response from agent based on selected level
        with st.spinner("Thinking..."):
            response = process_question_with_agent(prompt, current_chat["level"])

        # Display assistant message
        st.chat_message("assistant").markdown(response)
        messages.append({"role": "assistant", "content": response})

# Run the app
if __name__ == "__main__":
    app()
