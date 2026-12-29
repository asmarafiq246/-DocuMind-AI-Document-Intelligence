# 📄 DocuMind — AI Document Intelligence Assistant

**Your AI-Powered Document Intelligence Assistant**

DocuMind is an AI-powered document intelligence application that helps users upload PDF documents, extract information, generate summaries, identify document types, extract invoice details, and ask questions about their documents using Retrieval-Augmented Generation (RAG).

🌐 **Live Demo:** https://mspwqdjot6vmgnexsvhdih.streamlit.app/

## 🚀 Features

- **PDF Upload:** Upload PDF documents for processing.
- **Text Extraction:** Extract text from PDF files.
- **AI Document Summarization:** Generate summaries using Google Gemini.
- **Document Type Detection:** Identify document categories.
- **Invoice Information Extraction:** Extract important invoice details.
- **Ask Your Document:** Ask questions and receive AI-generated answers based on document content.
- **RAG Pipeline:** Retrieve relevant document chunks using ChromaDB.
- **Source References:** Display source page references with answers.

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| Streamlit | Web application interface |
| Google Gemini API | AI responses and summarization |
| ChromaDB | Vector database |
| Sentence Transformers | Text embeddings |
| PyMuPDF | PDF text extraction |
| NumPy | Numerical operations |

## ⚙️ How It Works

1. Upload a PDF document.
2. Extract text from the PDF.
3. Divide extracted text into smaller chunks.
4. Generate embeddings for document chunks.
5. Store embeddings in ChromaDB.
6. Retrieve relevant information based on user questions.
7. Generate answers using Google Gemini.
8. Display answers with source page references.

## 📂 Project Structure

```text
Project-02-AI-Document-Intelligence/
│
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── documents/
│   ├── SAMPLE BUSINESS INVOICE.pdf
│   └── SAMPLE BUSINESS INVOICE.docx
│
└── utils/
    ├── pdf_reader.py
    ├── gemini_client.py
    ├── chunker.py
    ├── embedding.py
    └── vector_store.py
```

*Note: The application currently processes PDF documents. The DOCX file is included as a sample reference.*

## 💻 Installation and Setup

Clone the repository:

```bash
git clone https://github.com/asmarafiq246/-DocuMind-AI-Document-Intelligence.git
```

Navigate to the project directory:

```bash
cd -DocuMind-AI-Document-Intelligence
```

Create a virtual environment:

```bash
python -m venv .venv
```

Activate the environment on Windows:

```powershell
.venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Create a `.env` file in the project root and add your Gemini API key:

```text
GEMINI_API_KEY=your_api_key_here
```

Run the application:

```bash
streamlit run app.py
```

## 🔐 Security

- API keys are stored in environment variables.
- The `.env` file is excluded from GitHub using `.gitignore`.
- Never publish API keys or other confidential information.

## 🎯 Project Objective

The objective of DocuMind is to demonstrate how Generative AI, Retrieval-Augmented Generation (RAG), vector databases, and document processing can be combined to build practical AI-powered business applications.

## 👩‍💻 Developer

**Applied AI Portfolio — Project 02**

Built with Python, Generative AI, and RAG technology.

---

⭐ If you find this project useful, consider giving the repository a star!
