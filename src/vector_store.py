from langchain_chroma import Chroma


def create_vector_store(chunks, embedding_model):
    """
    Create a Chroma vector database from document chunks.
    """

    db = Chroma.from_documents(
        documents=chunks,
        embedding=embedding_model,
        persist_directory="db"
    )

    return db