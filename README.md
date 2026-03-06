# Streamlit RAG Chat App

This Streamlit application includes a complete baseline RAG flow using:

- PDF reading with PyMuPDF (`fitz`)
- OpenAI embeddings
- LangChain `InMemoryVectorStore`
- Retriever-based context augmentation
- OpenAI chat completion for final answer

## What is included

- Chat interface using `st.chat_message` and `st.chat_input`
- Session-based chat history
- PDF upload in sidebar
- Build retriever action (in-memory)
- RAG toggle to switch between normal and retrieval-augmented responses

## Project structure

- `app.py` - main Streamlit UI and chat flow
- `rag.py` - RAG pipeline (PDF text extraction, chunking, embedding, retrieval, answer generation)
- `requirements.txt` - Python dependencies

## Quick start

1. Create and activate a virtual environment.
2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Create a `.env` file in the project root:

```env
OPENAI_API_KEY=your_openai_key_here
# Optional
OPENAI_MODEL=gpt-3.5-turbo
```

4. Run the app:

```bash
streamlit run app.py
```

## How to use

1. Upload a PDF in the sidebar.
2. Click **Build retriever**.
3. Enable **Use RAG pipeline**.
4. Ask questions in chat.

## RAG pipeline steps implemented

1. Read PDF text with `read_pdf_fitz()`.
2. Chunk text.
3. Create embeddings and store in `InMemoryVectorStore`.
4. Convert vector store to retriever and fetch top-k relevant chunks.
5. Build Q&A prompt with retrieved context.
6. Generate answer with OpenAI Chat Completions.

If context is insufficient, the model is instructed to answer: `I dont know`.
