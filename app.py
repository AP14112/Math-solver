import streamlit as st
import numexpr
from langchain_groq import ChatGroq
from langchain.chains import LLMMathChain,LLMChain
from langchain.prompts import PromptTemplate
from langchain_community.utilities import WikipediaAPIWrapper
from langchain.agents.agent_types import AgentType
from langchain.agents import initialize_agent, Tool
from dotenv import load_dotenv
from langchain.callbacks.streamlit import StreamlitCallbackHandler
from langchain.agents import AgentExecutor, create_tool_calling_agent
from langchain_core.prompts import ChatPromptTemplate
from langchain_community.tools import tool

st.set_page_config(page_title="Math solver", page_icon=":robot:")
st.title("Math problem solver")

groq_api_key=st.sidebar.text_input("Enter your Groq API Key", type="password")

if not groq_api_key:
    st.info("Please enter your groq api key to use the app")
    st.stop()


wikipedia_wrapper=WikipediaAPIWrapper()
@tool("wikipedia tool",description="Useful for when you need to look up a topic on wikipedia.")
def wikipedia_tool(query: str) -> str:
    return wikipedia_wrapper.run(query)
@tool("Calculator",description="Useful for when you need to solve math problems.")
def calculator(expression: str) -> str:
    try:
        return str(numexpr.evaluate(expression))
    except Exception as e:
        return f"Error: {e}"

prompt = ChatPromptTemplate.from_messages(
    [
        ("system", "You are a helpful assistant. You have access to tools. Use them when necessary."),
        ("human", "{input}"),
        ("placeholder", "{agent_scratchpad}"), 
    ]
)
tools = [wikipedia_tool, calculator]
llm_model = ChatGroq(api_key=groq_api_key, model="llama-3.1-8b-instant")
llm_chain=LLMChain(llm=llm_model, prompt=prompt)

agent = create_tool_calling_agent(llm=llm_model, tools=tools, prompt=prompt)

assistant_agent = AgentExecutor(agent=agent, tools=tools, verbose=False)
if "messages" not in st.session_state:
    st.session_state["messages"]=[
        {"role":"assistant","content":"Hi, I am a math chatbot who can answer your math queries."}
    ]
if st.sidebar.button("Clear Chat History"):
    st.session_state.messages = [
        {"role": "assistant", "content": "Hi, I am a math chatbot who can answer your math queries."}
    ]
    st.rerun()
for msg in st.session_state.messages:
    st.chat_message(msg["role"]).write(msg["content"])

def generate_response(user_question):
    response=assistant_agent.invoke({"input":user_question})
    return response

if question := st.chat_input("Enter your math problem here..."):
    st.session_state.messages.append({"role": "user", "content": question})
    st.chat_message("user").write(question)

    with st.spinner("Thinking..."):
        response_data = assistant_agent.invoke({"input": question})
        response = response_data['output']
        
        st.session_state.messages.append({"role": "assistant", "content": response})
        st.chat_message("assistant").write(response)