import streamlit as st
import os
import tempfile
import logging
from src.pdf_reader import PDFReader
from src.retriever import Retriever
from src.generator import Generator

# Set up logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s %(levelname)s %(message)s')
logger = logging.getLogger(__name__)

st.title("PDF RAG App")

uploaded_files = st.file_uploader("Upload PDF files", type=["pdf"], accept_multiple_files=True)

if uploaded_files:
    temp_dir = tempfile.mkdtemp()
    pdf_texts = []
    logger.info(f"Uploaded files: {[f.name for f in uploaded_files]}")
    for uploaded_file in uploaded_files:
        file_path = os.path.join(temp_dir, uploaded_file.name)
        with open(file_path, "wb") as f:
            f.write(uploaded_file.getbuffer())
        pdf_reader = PDFReader()
        pdf_reader.pdf_path = file_path
        pdf_reader.text = ""
        with open(file_path, 'rb') as f:
            reader = PDFReader()
            reader.pdf_path = file_path
            text = ""
            import PyPDF2
            pdf = PyPDF2.PdfReader(f)
            for page in pdf.pages:
                text += page.extract_text() or ""
            pdf_texts.append(text)
        logger.info(f"Extracted text from {uploaded_file.name} (length: {len(text)})")

    retriever = Retriever(pdf_texts)
    generator = Generator()

    st.success(f"{len(pdf_texts)} PDF(s) processed.")

    if 'chat_history' not in st.session_state:
        st.session_state.chat_history = []

    question = st.text_area("Ask a question about your PDFs:")
    if st.button("Ask") and question:
        logger.info(f"User question: {question}")
        relevant_docs = retriever.retrieve(question)
        logger.info(f"Top relevant docs: {[d[:100] for d in relevant_docs]}")
        answer = generator.generate_answer(relevant_docs, question=question)
        logger.info(f"Generated answer: {answer}")
        st.session_state.chat_history.append((question, answer))

    if st.session_state.chat_history:
        st.markdown("---")
        st.markdown("### Chat History")
        for q, a in st.session_state.chat_history:
            st.markdown(f"**Q:** {q}")
            st.markdown(f"**A:** {a}")
else:
    st.info("Please upload one or more PDF files to get started.")
