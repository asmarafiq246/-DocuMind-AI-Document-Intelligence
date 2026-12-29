# 📄 DocuMind — AI Document Intelligence

**Your AI-Powered Document Intelligence Assistant**

DocuMind is an AI-powered document intelligence application that helps users understand PDF documents through automated summarization, information extraction, document classification, and question answering.

## 🚀 Features

- **PDF Upload:** Upload PDF documents for processing.
- **Text Extraction:** Extract text from uploaded PDF files.
- **AI Document Summarization:** Generate concise summaries using Google Gemini.
- **Document Classification:** Automatically identify document types.
- **Invoice Information Extraction:** Extract important invoice fields such as supplier, invoice number, dates, subtotal, tax, and grand total.
- **Ask Your Document:** Ask questions about uploaded documents using Retrieval-Augmented Generation (RAG).
- **Source References:** Display relevant source-page references with answers.
- **Vector Search:** Store and retrieve document chunks using ChromaDB.

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Application development |
| Streamlit | User interface |
| Google Gemini API | AI generation and document understanding |
| PyMuPDF | PDF text extraction |
| Sentence Transformers | Text embeddings |
| ChromaDB | Vector database |
| NumPy | Numerical operations |
| python-dotenv | Environment variable management |

## 🧠 How It Works

1. User uploads a PDF document.
2. DocuMind extracts the document text.
3. The document is divided into smaller chunks.
4. Sentence Transformers generates embeddings.
5. ChromaDB stores the document chunks and embeddings.
6. Google Gemini generates summaries and extracts information.
7. For document questions, relevant chunks are retrieved and provided to Gemini.
8. The application returns an answer with source-page references.

## 📂 Project Structure

```text
DocuMind/
│
├── app.py
├── requirements.txt
├── .gitignore
├── README.md
│
├── documents/
│   ├── SAMPLE BUSINESS INVOICE.pdf
│   └── SAMPLE BUSINESS INVOICE.docx
│
└── utils/
    ├── chunker.py
    ├── embedding.py
    ├── gemini_client.py
    ├── pdf_reader.py
    ├── vector_store.py
    └── vector_store_backup.py
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd Project-02-AI-Document-Intelligence
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

### 3. Activate the environment

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure the Gemini API key

Create a `.env` file in the project root:

```env
GEMINI_API_KEY=your_gemini_api_key_here
```

Never publish your actual API key.

### 6. Run the application

```bash
streamlit run app.py
```

Open the local URL displayed in your terminal.

## 🧪 Sample Testing

DocuMind has been tested with fictional sample invoice documents.

Example capabilities:

- Identify the supplier.
- Extract invoice numbers and dates.
- Identify payment status.
- Extract subtotal, tax, and grand total.
- Answer questions about invoice information.
- Provide source-page references.

## 🔐 Security

- API keys are stored locally in `.env`.
- Environment files are excluded through `.gitignore`.
- Local virtual environments and ChromaDB storage are excluded from version control.

## 🎯 Project Objective

The objective of DocuMind is to demonstrate practical Applied AI skills through document intelligence, Large Language Models (LLMs), embeddings, vector databases, and Retrieval-Augmented Generation (RAG).

## 👩‍💻 Developer

**Developed as an Applied AI Portfolio Project.**

Built using Python, Google Gemini, Streamlit, and ChromaDB.