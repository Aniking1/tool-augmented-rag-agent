from langchain.memory import ConversationBufferMemory

memory = ConversationBufferMemory(
    memory_key="chat_history",
    return_messages=True
)

def save_to_memory(vectorstore, user_query, response):
    text = f"User: {user_query}\nAssistant: {response}"
    vectorstore.add_texts([text])
    