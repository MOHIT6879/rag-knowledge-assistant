import os
import shutil
import streamlit as st
from backend.embedding import load_documents, split_documents, embed_documents
from backend.rag_chain import get_rag_chain

st.set_page_config(page_title="RAG Knowledge Assistant", layout="wide")
st.title("📚 RAG Knowledge Assistant")

# Tabs for better UX
tab1, tab2 = st.tabs(["📁 Upload & Embed", "🧠 Ask Questions"])

with tab1:
    uploaded_files = st.file_uploader("Upload PDF or DOCX files", type=["pdf", "docx"], accept_multiple_files=True)

    if uploaded_files:
        os.makedirs("data/documents", exist_ok=True)
        st.write("Uploaded files:")
        for f in uploaded_files:
            st.markdown(f"- {f.name}")
            with open(f"data/documents/{f.name}", "wb") as f_out:
                f_out.write(f.read())
        st.success("Files saved successfully!")

    # Embed and Index button
    if st.button("📌 Embed and Index"):
        with st.spinner("Embedding documents..."):
            raw_docs = load_documents("data/documents")
            if raw_docs:
                split_docs = split_documents(raw_docs)
                embed_documents(split_docs)
                st.success("✅ Embedding & indexing complete!")
            else:
                st.warning("No documents found to embed.")

    # Clear button
    if st.button("🗑️ Clear Uploaded Docs"):
        shutil.rmtree("data/documents", ignore_errors=True)
        shutil.rmtree("data/vectordb", ignore_errors=True)
        st.success("All uploaded documents and embeddings cleared.")

with tab2:
    query = st.text_input("Ask a question about your documents:")

    if query:
        if not os.path.exists("data/vectordb"):
            st.error("⚠️ No documents embedded yet. Please upload and embed first.")
        else:
            with st.spinner("Finding answer..."):
                qa_chain = get_rag_chain()
                result = qa_chain({"query": query})

                st.markdown("### 🧠 Answer")
                st.write(result["result"])

                # Optional: Show matched chunks
                with st.expander("🔍 Top Matches"):
                    for i, doc in enumerate(result["source_documents"]):
                        st.markdown(f"**Doc {i+1}**: {doc.metadata.get('source', 'Unknown')}")
                        st.markdown(doc.page_content[:300] + "...")  # Preview
