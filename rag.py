import os
from langchain_community.document_loaders import TextLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import Chroma
from langchain_community.retrievers import BM25Retriever
from langchain.retrievers import EnsembleRetriever


def load_rag():
    # ------------------ 1. LOAD TEXT FILES ------------------ #
    documents = []

    data_path = "data"

    for file in os.listdir(data_path):
        if file.endswith(".txt"):
            file_path = os.path.join(data_path, file)
            loader = TextLoader(file_path, encoding="utf-8")
            documents.extend(loader.load())

    # ------------------ 2. SPLIT DOCUMENTS ------------------ #
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=50
    )
    docs = splitter.split_documents(documents)

    # ------------------ 3. EMBEDDINGS ------------------ #
    embeddings = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )

    # ------------------ 4. VECTOR STORE (CHROMA) ------------------ #
    vectorstore = Chroma.from_documents(
        docs,
        embedding=embeddings,
        persist_directory="chroma_db"
    )

    # ------------------ 5. VECTOR RETRIEVER ------------------ #
    vector_retriever = vectorstore.as_retriever(
        search_kwargs={"k": 3}
    )

    # ------------------ 6. BM25 RETRIEVER (KEYWORD SEARCH) ------------------ #
    bm25_retriever = BM25Retriever.from_documents(docs)
    bm25_retriever.k = 3

    # ------------------ 7. HYBRID RETRIEVER ------------------ #
    hybrid_retriever = EnsembleRetriever(
        retrievers=[bm25_retriever, vector_retriever],
        weights=[0.5, 0.5]
    )

    return hybrid_retriever