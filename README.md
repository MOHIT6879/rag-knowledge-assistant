📚 RAG Knowledge Assistant
A simple Retrieval-Augmented Generation (RAG) based Streamlit app that allows users to upload documents (PDF/DOCX), embed them using Sentence Transformers, and ask natural language questions answered by an LLM (via OpenRouter) based on document context.

🚀 Features
📁 Upload PDF and DOCX files

🧠 Embed documents with HuggingFace embeddings

🔍 Ask questions using LangChain's RetrievalQA

📌 Powered by OpenRouter (Moonshot/Kimi model)

🔐 Supports persistent ChromaDB vector store

🧾 Displays matched chunks as sources

✅ Clean UI with tabs (Upload & Ask)

🛠 Tech Stack
Frontend: Streamlit

LLM Backend: OpenRouter (moonshotai/kimi-k2:free)

Framework: LangChain

Embeddings: Sentence Transformers (MiniLM-L6-v2)

Vector Store: ChromaDB

Loader Support: PyPDFLoader, Docx2txtLoader

📂 Project Structure

RAG-KNOWLEDGE-ASSISTANT/
│
├── backend/
│   ├── embedding.py       # Document loading, splitting, embedding
│   ├── db.py              # Embedding model and Chroma vector store
│   ├── rag_chain.py       # Retrieval chain with OpenRouter LLM
│   └── utils.py           # Helper utilities
│
├── data/
│   ├── documents/         # Uploaded documents
│   └── vectordb/          # Persistent vector store
│
├── app.py                 # Streamlit app
├── .env                   # API keys (not committed)
└── README.md              # This file
🔐 .env Format
Create a .env file at the root:

OPENROUTER_API_KEY=your_openrouter_key_here

🧪 Example Questions
After uploading company documents, try questions like:

"What products does the company offer?"

"Which technologies are used in the AI stack?"

"What is the company’s vision?"

"List the company’s industry use cases."

▶️ How to Run Locally
Clone the repo

git clone https://github.com/MOHIT6879/rag-knowledge-assistant.git
cd rag-knowledge-assistant

Install dependencies

pip install -r requirements.txt

Add your .env file

echo "OPENROUTER_API_KEY=your_key_here" > .env

Start the app

streamlit run app.py
