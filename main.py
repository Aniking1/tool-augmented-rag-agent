import sys
import os
from dotenv import load_dotenv

# ------------------ LANGCHAIN IMPORTS ------------------ #
from langchain_openai import ChatOpenAI
from langchain.agents import initialize_agent, AgentType
#from langchain_community.memory import ConversationBufferMemory
from langchain.memory import ConversationBufferMemory

# ------------------ TOOLS IMPORTS ------------------ #
from tools import (
    get_flight_schedule,
    get_hotel_booking,
    convert_currency,
    create_rag_tool
)

# ------------------ RAG IMPORT ------------------ #
from rag import load_rag

# ------------------ LOAD ENV ------------------ #
load_dotenv()
OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")

# ------------------ LLM SETUP ------------------ #
llm = ChatOpenAI(
    model="nvidia/nemotron-3-nano-30b-a3b:free",
    base_url="https://openrouter.ai/api/v1",
    api_key=OPENROUTER_API_KEY,
    temperature=0.7
)

# ------------------ LOAD RAG ------------------ #
retriever = load_rag()

# Create RAG tool
rag_tool = create_rag_tool(retriever)

# ------------------ TOOLS ------------------ #
tools = [
    get_flight_schedule,
    get_hotel_booking,
    convert_currency,
    rag_tool
]

# ------------------ MEMORY ------------------ #
memory = ConversationBufferMemory(
    memory_key="chat_history",
    return_messages=True
)

# ------------------ AGENT ------------------ #
agent = initialize_agent(
    tools=tools,
    llm=llm,
    agent=AgentType.CHAT_CONVERSATIONAL_REACT_DESCRIPTION,
    memory=memory,
    verbose=True
)

# ------------------ VECTOR MEMORY SAVE FUNCTION ------------------ #
def save_to_vector_memory(user_query, response):
    try:
        vectorstore = retriever.retrievers[1].vectorstore
        text = f"User: {user_query}\nAssistant: {response}"
        vectorstore.add_texts([text])
    except Exception as e:
        print(f"[Warning] Could not save to vector memory: {e}")

# ------------------ CLI INPUT ------------------ #
if len(sys.argv) < 2:
    print("Please provide a query. Example:")
    print('python main.py "Plan a trip from Lagos to Abuja"')
    sys.exit(1)

query = sys.argv[1]

# ------------------ RUN AGENT ------------------ #
response = agent.run(query)

# ------------------ SAVE MEMORY ------------------ #
save_to_vector_memory(query, response)

# ------------------ OUTPUT ------------------ #
print("\n================ FINAL RESPONSE ================\n")
print(response)

print("\n================ CONVERSATION HISTORY ================\n")
print(memory.buffer)