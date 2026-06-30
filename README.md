# 🚀 Enterprise Knowledge Search System

An AI-powered Enterprise Knowledge Search System built with **Django**, **ChromaDB**, **Sentence Transformers**, and **Groq LLM**.

This project allows users to upload enterprise documents (PDF, DOCX, TXT, CSV), automatically generate embeddings, store them in a vector database, and ask natural language questions about the uploaded documents.

---

# 📌 Features

✅ Upload Multiple Documents

✅ PDF Text Extraction

✅ DOCX Support

✅ TXT Support

✅ CSV Support

✅ Smart Text Chunking

✅ Sentence Transformer Embeddings

✅ ChromaDB Vector Database

✅ Semantic Search

✅ BM25 Keyword Search

✅ Hybrid Search

✅ AI Question Answering using Groq LLM

✅ Django Web Interface

---

# 🛠 Tech Stack

| Technology | Purpose |
|------------|---------|
| Python | Programming Language |
| Django | Backend Framework |
| ChromaDB | Vector Database |
| Sentence Transformers | Embeddings |
| LangChain | Text Processing |
| Groq API | Large Language Model |
| HTML/CSS | Frontend |
| SQLite | Database |

---

# 🏗 Project Architecture

```
                   User
                     │
                     ▼
            Upload Documents
                     │
                     ▼
             Text Extraction
                     │
                     ▼
             Smart Chunking
                     │
                     ▼
          Sentence Embeddings
                     │
                     ▼
               ChromaDB
                     │
                     ▼
      Vector Search + BM25 Search
                     │
                     ▼
             Hybrid Retrieval
                     │
                     ▼
                 Groq LLM
                     │
                     ▼
                Final Answer
```

---

# 📂 Project Structure

```
Enterprise_Knowledge_Ingestion/

│
├── chat/
│
├── config/
│
├── ingestion/
│
├── media/
│
├── templates/
│
├── manage.py
│
├── requirements.txt
│
└── README.md
```

---

# ⚙ Installation

## Clone Repository

```bash
git clone https://github.com/prabhat7754/Enterprise_Knowledge_Ingestion.git
```

Move into the project folder

```bash
cd Enterprise_Knowledge_Ingestion
```

Create Virtual Environment

```bash
python -m venv venv
```

Activate Virtual Environment

Windows

```bash
venv\Scripts\activate
```

Install Dependencies

```bash
pip install -r requirements.txt
```

Run Server

```bash
python manage.py runserver
```

Open

```
http://127.0.0.1:8000/
```

---

# 💬 Example Questions

- What is my registration number?
- What is my roll number?
- What is my date of birth?
- Who is the applicant?
- What is the payment amount?
- What is the community certificate number?

---

# 📈 Current Features

- Multi Document Upload
- Semantic Search
- Vector Search
- BM25 Search
- Hybrid Search
- AI Chat
- ChromaDB
- Groq LLM Integration

---

# 🚀 Future Improvements

- Cross Encoder Re-ranking
- Metadata-aware Retrieval
- Source Citation
- OCR Support
- Image Understanding
- Chat History
- Authentication
- PostgreSQL
- Docker
- REST API
- Admin Dashboard
- Deployment on Cloud

---

# 📸 Screenshots

Coming Soon

- Home Page
- Upload Page
- Chat Interface
- Search Results

---

# 👨‍💻 Author

**Prabhat Singh**

GitHub:

https://github.com/prabhat7754

---

# ⭐ Support

If you found this project helpful, please consider giving it a ⭐ on GitHub.