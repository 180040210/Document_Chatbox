import os
import tempfile
from typing import List

import streamlit as st
from dotenv import load_dotenv

from utils.pdf_loader import load_pdf_documents
from utils.qa_chain import answer_question
from utils.vector_store import build_vector_store


load_dotenv()

st.set_page_config(page_title="Document Q&A Chatbot", page_icon="📄", layout="wide")
st.title("📄 Document Q&A Chatbot")
st.caption("Upload PDF files and ask questions grounded in your documents.")

if "vector_store" not in st.session_state:
    st.session_state.vector_store = None
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

api_key = os.getenv("OPENAI_API_KEY", "").strip()
if not api_key:
    st.error("OPENAI_API_KEY is missing. Add it to your .env file.")
    st.stop()

uploaded_files = st.file_uploader(
    "Upload one or more PDF files",
    type=["pdf"],
    accept_multiple_files=True,
)

if st.button("Process Documents", type="primary", use_container_width=True):
    if not uploaded_files:
        st.warning("Please upload at least one PDF file.")
    else:
        try:
            with st.spinner("Reading PDFs and building vector store..."):
                temp_paths: List[str] = []
                for file in uploaded_files:
                    with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as tmp:
                        tmp.write(file.read())
                        temp_paths.append(tmp.name)

                docs = load_pdf_documents(temp_paths)
                st.session_state.vector_store = build_vector_store(docs)

            st.success("Documents processed successfully.")
        except Exception as exc:
            st.exception(exc)

st.divider()

user_question = st.text_input("Ask a question about your documents")

if st.button("Get Answer", use_container_width=True):
    if st.session_state.vector_store is None:
        st.warning("Please process documents first.")
    elif not user_question.strip():
        st.warning("Please enter a question.")
    else:
        try:
            with st.spinner("Searching and generating answer..."):
                response = answer_question(
                    vector_store=st.session_state.vector_store,
                    question=user_question.strip(),
                )

            answer_text = response.get("result", "No answer generated.")
            sources = response.get("source_documents", [])

            st.session_state.chat_history.append(
                {"question": user_question.strip(), "answer": answer_text, "sources": sources}
            )
        except Exception as exc:
            st.exception(exc)

for item in reversed(st.session_state.chat_history):
    with st.container(border=True):
        st.markdown(f"**Q:** {item['question']}")
        st.markdown(f"**A:** {item['answer']}")
        if item["sources"]:
            st.markdown("**Sources:**")
            for idx, src in enumerate(item["sources"], start=1):
                metadata = src.metadata or {}
                source_name = metadata.get("source", "Unknown Source")
                page = metadata.get("page")
                page_info = f" (page {page + 1})" if isinstance(page, int) else ""
                snippet = src.page_content[:250].replace("\n", " ")
                st.markdown(f"- [{idx}] `{source_name}`{page_info}: {snippet}...")
