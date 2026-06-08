# 📊 Microsoft Financial Report AI Assistant

A Retrieval-Augmented Generation (RAG) chatbot that analyzes Microsoft's financial reports using local LLMs and vector embeddings.

## Features

- **PDF Analysis**: Extracts and processes financial report data
- **Vector Search**: Uses ChromaDB for semantic similarity search
- **Local LLM**: Runs on Ollama (no API keys needed)
- **Streamlit UI**: Clean web interface for asking questions
- **Source Citations**: Returns relevant document excerpts for transparency

## Project Structure

```
├── app.py              # Streamlit web interface
├── ingest.py           # PDF ingestion & vector DB creation
├── rag.py              # RAG chain & retrieval logic
├── data/               # Financial report PDFs
├── vectorstore/        # ChromaDB vector database
├── requirements.txt    # Python dependencies
└── venv/               # Virtual environment
```

## Setup & Installation

### Prerequisites
- Python 3.9+
- [Ollama](https://ollama.ai/) installed and running
- `ollama pull phi4` (or `llama3`, `qwen3`)

### Steps

1. **Create Virtual Environment**
   ```bash
   python -m venv venv
   venv\Scripts\activate  # Windows
   source venv/bin/activate  # macOS/Linux
   ```

2. **Install Dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Ingest Financial Report**
   ```bash
   python ingest.py
   ```
   This creates a vector database from `data/Financial_Report_2025.pdf`

4. **Run the Application**
   ```bash
   streamlit run app.py
   ```
   Open browser to `http://localhost:8501`

## How It Works

1. **Ingestion** (`ingest.py`):
   - Loads PDF document
   - Splits into 1000-character chunks (200 overlap)
   - Generates embeddings using HuggingFace's `sentence-transformers/all-MiniLM-L6-v2`
   - Stores vectors in ChromaDB

2. **Retrieval** (`rag.py`):
   - User query → Embedding → Semantic search in ChromaDB
   - Retrieves top 4 most relevant chunks

3. **Generation**:
   - Sends context + query to local Ollama LLM
   - Returns answer with source documents

## Configuration

### Change LLM Model
Edit `rag.py`:
```python
llm = Ollama(model="llama3")  # Options: phi4, llama3, qwen3, etc.
```

### Adjust Chunk Size
Edit `ingest.py`:
```python
splitter = RecursiveCharacterTextSplitter(
    chunk_size=1500,  # Larger = fewer chunks
    chunk_overlap=300
)
```

### Change Retrieval Count
Edit `rag.py`:
```python
retriever = vectordb.as_retriever(search_kwargs={"k": 8})  # Retrieve 8 docs instead of 4
```

## Troubleshooting

| Issue | Solution |
|-------|----------|
| Ollama connection error | Ensure Ollama is running: `ollama serve` |
| Model not found | Pull the model: `ollama pull phi4` |
| Embedding model fails | Check internet connection for HuggingFace downloads |
| PDF not found | Verify file exists at `data/Financial_Report_2025.pdf` |

## Technologies Used

- **LangChain**: LLM orchestration framework
- **ChromaDB**: Vector database
- **Ollama**: Local LLM runtime
- **Streamlit**: Web UI framework
- **HuggingFace**: Sentence embeddings
- **PyPDF**: PDF processing

## Future Enhancements

- [ ] Support multiple financial reports
- [ ] Add conversation memory
- [ ] Implement streaming responses
- [ ] Add chart/image analysis
- [ ] Export analysis to reports
