# 📚 PDF Chatbot

A RAG (Retrieval-Augmented Generation) chatbot that lets you upload any PDF and ask questions about its contents — powered by **Google Gemini** and **ChromaDB**.

---

## 🗂️ Project Structure

```
PDF-Chatbot/
├── app.py                  # Streamlit entry point
├── requirements.txt        # Project dependencies
├── README.md               # This file
├── .env                    # API keys (DO NOT commit)
├── data/
│   ├── pdfs/               # Uploaded PDFs (auto-created)
│   └── chrom_db/           # ChromaDB vector store (auto-created)
└── src/
    ├── __init__.py
    ├── pdf_loader.py       # Loads PDF → LangChain Documents
    ├── splitter.py         # Splits documents into chunks
    ├── embeddings.py       # Google Gemini embeddings
    ├── vector_store.py     # ChromaDB vector store creation
    ├── retriever.py        # Retriever from vector store
    ├── llm.py              # Google Gemini LLM setup
    ├── prompts.py          # RAG prompt template
    └── chains.py           # RAG chain assembly
```

---

## ⚙️ How It Works

```
PDF Upload → Load → Split into Chunks → Embed (Gemini) → Store in ChromaDB
                                                                    ↓
User Question → Embed Question → Retrieve Top-3 Chunks → Gemini LLM → Answer
```

---

## 🚀 Setup & Installation

### 1. Clone the repository
```bash
git clone <your-repo-url>
cd PDF-Chatbot
```

### 2. Create a virtual environment
```bash
python -m venv .venv

# Windows
.venv\Scripts\activate

# macOS/Linux
source .venv/bin/activate
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Set up environment variables

Create a `.env` file in the `PDF-Chatbot/` directory:
```env
GOOGLE_API_KEY=your_google_api_key_here
```

> Get your API key from [Google AI Studio](https://aistudio.google.com/app/apikey)

### 5. Run the app
```bash
streamlit run app.py
```

The app will open at `http://localhost:8501`

---

## 📦 Dependencies

| Package | Version | Purpose |
|---|---|---|
| `streamlit` | 1.58.0 | Web UI |
| `langchain` | 1.3.4 | Core LangChain framework |
| `langchain-core` | 1.4.0 | Prompts, runnables |
| `langchain-classic` | 1.0.7 | `create_retrieval_chain`, `create_stuff_documents_chain` |
| `langchain-community` | 0.4.2 | `PyPDFLoader` |
| `langchain-text-splitters` | 1.1.2 | `RecursiveCharacterTextSplitter` |
| `langchain-google-genai` | 4.2.4 | Gemini LLM + Embeddings |
| `langchain-chroma` | latest | ChromaDB LangChain wrapper |
| `chromadb` | latest | Vector database |
| `pypdf` | 6.12.2 | PDF parsing |
| `python-dotenv` | 1.2.2 | Load `.env` variables |
| `google-generativeai` | 0.8.6 | Google GenAI SDK |

---

## 💡 Usage

1. **Upload a PDF** using the file uploader
2. Click **"Process PDF"** to build the knowledge base
3. **Ask any question** about the document in the text box
4. The AI will answer using **only** the content from your PDF

---

## 🔧 Configuration

You can tweak these settings in the source files:

| Setting | File | Default | Description |
|---|---|---|---|
| Chunk size | `src/splitter.py` | `1000` | Characters per chunk |
| Chunk overlap | `src/splitter.py` | `200` | Overlap between chunks |
| Retrieved chunks | `src/retriever.py` | `3` | Top-k results |
| LLM temperature | `src/llm.py` | `0.4` | Response creativity |
| Gemini model | `src/llm.py` | `gemini-2.5-Flash` | LLM model |
| Embedding model | `src/embeddings.py` | `gemini-embedding-2-preview` | Embedding model |

---

## ⚠️ Common Errors & Fixes

| Error | Cause | Fix |
|---|---|---|
| `No module named 'langchain.chains'` | LangChain v1.x moved chains | Use `langchain_classic.chains` |
| `File path is not a valid file` | Wrong path passed to PyPDFLoader | Ensure variable (not string literal) is used |
| `Missing variables {'question'}` | Prompt uses `{question}` but chain sends `{input}` | Use `{input}` in prompt template |
| `GOOGLE_API_KEY not set` | Missing `.env` file | Create `.env` with your API key |

---

## 📝 Notes

- The `data/` folder is auto-created on first run — no manual setup needed
- PDFs are saved locally in `data/pdfs/` and the vector store in `data/chrom_db/`
- The chatbot strictly answers from document content only (no hallucination outside context)
