from src.loader import load_pdf
from src.splitter import split_documents
from src.embeddings import get_embedding_model
from src.vector_store import create_vector_store
from src.retriever import get_retriever
from src.llm import get_llm


class RAGPipeline:

    def __init__(self):
        self.embedding_model = get_embedding_model()
        self.llm = get_llm()

        self.all_chunks = []
        self.db = None
        self.retriever = None

    def process_pdf(self, pdf_path):
        """
        Load a PDF, split it into chunks,
        and add it to the existing knowledge base.
        """

        documents = load_pdf(pdf_path)

        chunks = split_documents(documents)

        # Store chunks from every uploaded PDF
        self.all_chunks.extend(chunks)

        # Create a single vector database
        self.db = create_vector_store(
            self.all_chunks,
            self.embedding_model
        )

        self.retriever = get_retriever(self.db)

    def ask(self, question):

        if self.retriever is None:
            return {
                "answer": "Please upload at least one PDF.",
                "sources": []
            }

        # Retrieve relevant chunks
        docs = self.retriever.invoke(question)

        context = "\n\n".join(
            doc.page_content for doc in docs
        )

        prompt = f"""
You are an AI assistant.

Answer ONLY using the given context.

If the answer is not present,
reply:
'I couldn't find that information in the uploaded documents.'

Context:
{context}

Question:
{question}
"""

        response = self.llm.invoke(prompt)

        sources = []

        for doc in docs:

            sources.append(
                {
                    "source": doc.metadata.get(
                        "source",
                        "Unknown PDF"
                    ),
                    "page": doc.metadata.get(
                        "page",
                        0
                    ) + 1
                }
            )

        return {
            "answer": response.content,
            "sources": sources
        }