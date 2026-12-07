import os
import streamlit as st

from src.pdf_loader import load_pdf
from src.splitter import split_documents
from src.embeddings import get_embeddings
from src.vector_store import create_vector_store
from src.retriever import get_retriever
from src.chains import create_rag_chain



# --------------------------
# Page Config
# --------------------------

st.set_page_config(
    page_title="Chat With PDF",
    page_icon="📚",
    layout="wide"
)


# --------------------------
# Session State
# --------------------------

if "rag_chain" not in st.session_state:
    st.session_state.rag_chain = None


# --------------------------
# Title
# --------------------------

st.title("📚 Chat With PDF")


# --------------------------
# Create Folder
# --------------------------

os.makedirs(
    "data/pdfs",
    exist_ok=True
)


# --------------------------
# Upload PDF
# --------------------------

uploaded_file = st.file_uploader(
    "Upload PDF",
    type=["pdf"]
)

if uploaded_file:
    
    pdf_path = os.path.join("data/pdfs",uploaded_file.name)
    
    with open(pdf_path,"wb") as f :
        f.write(uploaded_file.getbuffer())
        
    st.success("Pdf uploaded successfully")
    
    if st.button("Process pdf"):
        with st.spinner("creating knowledge base"):
            
            # 1. Load pdf
            documents = load_pdf(pdf_path)
            
            # 2. split the document
            
            chunks = split_documents(documents)
            
            # 3. Embeddings
            embedding = get_embeddings()
            
            # 4. Vectore Store
            vector_store = create_vector_store(chunks, embedding)
            
            # 5. Retrievers
            retriever = get_retriever(vector_store)
            
            # 6. RAG chain
            rag_chain = create_rag_chain(retriever)
            
            # save chain 
            st.session_state.rag_chain = rag_chain
            

# --------------------------
# Ask Questions
# --------------------------

if st.session_state.rag_chain:

    st.divider()

    st.subheader("Ask Questions")

    question = st.text_input(
        "Enter your question"
    )

    if question:

        with st.spinner("Searching Document..."):

            response = st.session_state.rag_chain.invoke(
                {
                    "input": question
                }
            )

        st.subheader("Answer")

        st.write(
            response["answer"]
        )