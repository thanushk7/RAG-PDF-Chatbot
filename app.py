import streamlit as st
import tempfile
from src.rag_pipeline import RAGPipeline

# -----------------------------------
# Page Configuration
# -----------------------------------
st.set_page_config(
    page_title="AI PDF Chatbot",
    page_icon="🤖",
    layout="wide"
)

st.title("🤖 AI PDF Chatbot")

# -----------------------------------
# Initialize Session State
# -----------------------------------
if "pipeline" not in st.session_state:
    st.session_state.pipeline = RAGPipeline()

if "messages" not in st.session_state:
    st.session_state.messages = []

if "processed_files" not in st.session_state:
    st.session_state.processed_files = []

# -----------------------------------
# Sidebar
# -----------------------------------
with st.sidebar:

    st.header("📄 Upload PDF(s)")

    uploaded_files = st.file_uploader(
        "Choose PDF(s)",
        type=["pdf"],
        accept_multiple_files=True
    )

    if uploaded_files:

        new_files = [
            f for f in uploaded_files
            if f.name not in st.session_state.processed_files
        ]

        if new_files:

            with st.spinner("Processing PDFs..."):

                for uploaded_file in new_files:

                    with tempfile.NamedTemporaryFile(
                        delete=False,
                        suffix=".pdf"
                    ) as tmp:

                        tmp.write(uploaded_file.read())
                        pdf_path = tmp.name

                    st.session_state.pipeline.process_pdf(pdf_path)

                    st.session_state.processed_files.append(uploaded_file.name)

            st.success(
                f"✅ {len(st.session_state.processed_files)} PDF(s) Ready!"
            )

    if st.button("🗑️ Clear Chat"):

        st.session_state.messages = []
        st.rerun()

# -----------------------------------
# Display Chat History
# -----------------------------------
for message in st.session_state.messages:

    with st.chat_message(message["role"]):

        st.write(message["content"])

        if (
            message["role"] == "assistant"
            and "sources" in message
            and message["sources"]
        ):

            with st.expander("📚 Sources"):

                displayed = set()

                for source in message["sources"]:

                    key = (
                        source["source"],
                        source["page"]
                    )

                    if key not in displayed:

                        displayed.add(key)

                        st.write(
                            f"📄 {source['source']} | Page {source['page']}"
                        )

# -----------------------------------
# Chat Input
# -----------------------------------
question = st.chat_input("Ask a question...")

if question:

    # Save user message
    st.session_state.messages.append(
        {
            "role": "user",
            "content": question
        }
    )

    with st.chat_message("user"):
        st.write(question)

    # Get answer
    with st.spinner("Thinking..."):

        result = st.session_state.pipeline.ask(question)

    answer = result["answer"]
    sources = result["sources"]

    # Save assistant message
    st.session_state.messages.append(
        {
            "role": "assistant",
            "content": answer,
            "sources": sources
        }
    )

    with st.chat_message("assistant"):

        st.write(answer)

        if sources:

            with st.expander("📚 Sources"):

                displayed = set()

                for source in sources:

                    key = (
                        source["source"],
                        source["page"]
                    )

                    if key not in displayed:

                        displayed.add(key)

                        st.write(
                            f"📄 {source['source']} | Page {source['page']}"
                        )