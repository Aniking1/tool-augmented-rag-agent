#  Tool-Augmented RAG Agent with Hybrid Retrieval (LangChain)

##  Overview

This project implements a **Tool-Augmented Retrieval-Augmented Generation (RAG) Agent** using LangChain.
The system combines **LLM reasoning, tool usage, hybrid document retrieval, and long-term memory** to create an intelligent travel assistant.

The agent can:

* Answer questions from internal documents (RAG)
* Use external tools (flight, hotel, currency)
* Perform hybrid retrieval (vector + keyword search)
* Maintain both short-term and long-term memory
* Accept user queries via command-line interface (CLI)

---

##  Features

*  **Hybrid Retrieval**

  * Combines semantic search (vector embeddings) and keyword search (BM25)
*  **Tool-Augmented Agent**

  * Flight scheduling
  * Hotel booking
  * Currency conversion
  * Internal knowledge retrieval (RAG)
*  **Memory System**

  * Short-term: Conversation buffer
  * Long-term: Stored in vector database (ChromaDB)
*  **Dynamic Document Loading**

  * Automatically loads and indexes files from `data/` directory
*  **CLI Interface**

  * Run queries directly from terminal

---

##  Project Structure

```
tool-augmented-rag-agent/
│
├── main.py              # Entry point (agent execution)
├── tools.py             # Tool definitions
├── rag.py               # RAG + hybrid retrieval setup
├── memory.py            # Memory handling (optional)
│
├── data/                # Knowledge base (text files)
│   ├── travel_policy.txt
│   ├── faq.txt
│   └── destination_info.txt
│
├── chroma_db/           # Vector database (auto-generated)
│
├── .env                 # Environment variables (not committed)
├── .env-example         # Sample env file
├── requirements.txt     # Dependencies
└── README.md
```

---

##  Installation

### 1. Clone the Repository

```bash
git clone https://github.com/your-username/tool-augmented-rag-agent.git
cd tool-augmented-rag-agent
```

### 2. Create Virtual Environment (Optional but Recommended)

```bash
python -m venv venv
source venv/bin/activate   # Mac/Linux
venv\Scripts\activate      # Windows
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

---

##  Environment Variables

Create a `.env` file in the root directory:

```
OPENROUTER_API_KEY=your_openrouter_api_key
HF_API_KEY=your_huggingface_api_key
```

Example file is provided as `.env-example`.

---

##  Data Setup

Place your knowledge files inside the `data/` folder:

Example:

* `travel_policy.txt`
* `faq.txt`
* `destination_info.txt`

These files are automatically loaded and indexed for retrieval.

---

##  Usage

Run the agent from the command line:

```bash
python main.py "Plan a trip from Lagos to Abuja for 3 nights"
```

---

##  Example Queries

```bash
python main.py "What are your travel policies?"
python main.py "Plan a trip to Abuja and convert cost to naira"
python main.py "Tell me about Abuja"
```

---

##  How It Works

1. **User Query** → Passed via CLI
2. **Agent (LLM)** decides next action
3. Agent may:

   * Call a tool (flight, hotel, currency)
   * Query internal knowledge (RAG)
4. **Hybrid Retriever**:

   * Vector search (ChromaDB + embeddings)
   * Keyword search (BM25)
5. Results are combined and returned
6. Conversation is stored:

   * In memory buffer
   * In vector database (long-term memory)

---

##  Tools Implemented

| Tool             | Description                                 |
| ---------------- | ------------------------------------------- |
|  Flight Tool   | Returns flight schedule and pricing         |
|  Hotel Tool    | Calculates hotel booking cost               |
|  Currency Tool | Converts USD to NGN                         |
|  RAG Tool      | Retrieves internal knowledge from documents |

---

##  Tech Stack

* **LangChain**
* **ChromaDB**
* **HuggingFace Embeddings**
* **OpenRouter LLM (Nemotron 3 Nano)**
* **Python**

---

##  Notes

* No API endpoints are used (as per requirements)
* All outputs are printed to standard output
* Data files must exist in `data/` directory
* Ensure `.env` is properly configured

---

##  Submission Requirements Checklist

*  Hybrid retrieval implemented
*  Tool-augmented agent
*  RAG system with dynamic data loading
*  Memory stored in vector database
*  CLI-based execution
*  Public GitHub repository

---

##  Acknowledgements

* LangChain Documentation
* Hybrid Retrieval implementation reference
* KodeCamp AI for Developers Track

---

##  Contact

For questions or collaboration, feel free to reach out.
