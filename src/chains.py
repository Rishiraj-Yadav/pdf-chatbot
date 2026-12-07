from langchain_classic.chains.combine_documents import (
    create_stuff_documents_chain
)

from langchain_classic.chains import (
    create_retrieval_chain
)

from src.prompts import RAG_PROMPT
from src.llm import get_llm


def create_rag_chain(retriever):

    llm = get_llm()

    document_chain = create_stuff_documents_chain(
        llm,
        RAG_PROMPT
    )

    rag_chain = create_retrieval_chain(
        retriever,
        document_chain
    )

    return rag_chain