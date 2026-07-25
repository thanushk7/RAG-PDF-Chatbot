# 🤖 RAG PDF Chatbot

An AI-powered chatbot that allows users to upload one or more PDF documents and ask questions about their content using Retrieval-Augmented Generation (RAG).

---

## 🚀 Features

- 📄 Upload one or multiple PDF files
- 💬 Ask questions in natural language
- 🧠 Retrieval-Augmented Generation (RAG)
- 🔍 Semantic search with ChromaDB
- 📚 Source citations with page numbers
- 📝 Chat history
- 🗑️ Clear chat option
- ⚡ Interactive Streamlit interface

---

## 🛠️ Tech Stack

- Python
- Streamlit
- LangChain
- ChromaDB
- Sentence Transformers
- PyPDF
- Hugging Face Transformers
- PyTorch

---

## 📂 Project Structure

```
RAG-PDF-Chatbot/
│── app.py
│── requirements.txt
│── README.md
│── src/
│   ├── loader.py
│   ├── splitter.py
│   ├── embeddings.py
│   ├── vector_store.py
│   ├── retriever.py
│   ├── llm.py
│   └── rag_pipeline.py
│── data/
│── screenshots/
```

---

## ⚙️ Installation

Clone the repository:

```bash
git clone https://github.com/YOUR_USERNAME/RAG-PDF-Chatbot.git
```

Move into the project:

```bash
cd RAG-PDF-Chatbot
```

Create a virtual environment:

```bash
python -m venv .venv
```

Activate it:

**Windows**

```bash
.venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the application:

```bash
streamlit run app.py
```

---

## 📸 Screenshots

Add screenshots here.

Example:

- Home Page
- Upload PDF
- Chat Interface
- Source Citations

---

## 🎯 Future Improvements

- Support additional document formats (DOCX, TXT)
- Conversation memory
- Better retrieval optimization
- Cloud deployment
- User authentication

---

## 👨‍💻 Author

**Nazriya T**

GitHub: https://github.com/YOUR_USERNAME
