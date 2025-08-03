import os
from dotenv import load_dotenv
from langchain.vectorstores import Chroma
from langchain.embeddings import HuggingFaceEmbeddings

load_dotenv()

def get_embeddings_model():
    return HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")

def save_to_vectordb(docs, persist_directory="data/vectordb"):
    embeddings = get_embeddings_model()
    vectordb = Chroma.from_documents(documents=docs, embedding=embeddings, persist_directory=persist_directory)
    vectordb.persist()
    return vectordb

def load_vectordb(persist_directory="data/vectordb"):
    embeddings = get_embeddings_model()
    vectordb = Chroma(persist_directory=persist_directory, embedding_function=embeddings)
    return vectordb
