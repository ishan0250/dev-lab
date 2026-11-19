import streamlit as st
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import AIMessage, HumanMessage, SystemMessage

# Load environment variables (API Key)
load_dotenv()

st.title("AI Freelancer Chatbot")

# 1. Initialize LangChain Model
model = ChatGoogleGenerativeAI(model="gemini-1.5-flash")

# 2. Initialize Conversation History in Session State
if "messages" not in st.session_state:
    st.session_state.messages = [
        SystemMessage(content="You are a experienced gen ai and fullstack developer and freelancer")
    ]

# 3. Display Chat History (Skipping SystemMessage)
for msg in st.session_state.messages:
    if isinstance(msg, HumanMessage):
        with st.chat_message("user"):
            st.markdown(msg.content)
    elif isinstance(msg, AIMessage):
        with st.chat_message("assistant"):
            st.markdown(msg.content)

# 4. Handle User Input
prompt = st.chat_input("YOU :")

if prompt:
    # Display user input in UI
    with st.chat_message("user"):
        st.markdown(prompt)
    
    # Append HumanMessage to LangChain history
    st.session_state.messages.append(HumanMessage(content=prompt))
    
    # Generate model response
    response = model.invoke(st.session_state.messages)
    
    # Extract clean text string
    bot_text = response.content[0]["text"] if isinstance(response.content, list) else response.content
    
    # Display assistant response in UI
    with st.chat_message("assistant"):
        st.markdown(bot_text)
    
    # Append AIMessage to LangChain history
    st.session_state.messages.append(AIMessage(content=bot_text))