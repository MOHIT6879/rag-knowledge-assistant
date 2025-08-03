import os
from dotenv import load_dotenv
from langchain.chains import RetrievalQA
from langchain.chat_models import ChatOpenAI
from .db import load_vectordb

load_dotenv()
api_key = os.getenv("OPENROUTER_API_KEY")

def get_rag_chain(persist_directory="data/vectordb"):
    vectordb = load_vectordb(persist_directory)
    retriever = vectordb.as_retriever(search_kwargs={"k": 3})

    llm = ChatOpenAI(
        model_name="moonshotai/kimi-k2:free",
        openai_api_base="https://openrouter.ai/api/v1",
        openai_api_key=api_key,
        temperature=0.7,
    )

    qa_chain = RetrievalQA.from_chain_type(
        llm=llm,
        retriever=retriever,
        return_source_documents=True
    )
    return qa_chain
