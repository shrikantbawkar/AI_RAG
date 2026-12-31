# Document Search App

A Streamlit application for asking questions about a collection of web documents. It uses retrieval-augmented generation (RAG): relevant text is retrieved from indexed documents and passed to a language model, which generates an answer grounded in that context.

## Features

- Loads web pages configured in `Config.DEFAULT_URLS`.
- Splits loaded content into overlapping text chunks.
- Embeds chunks with a Hugging Face sentence-transformer model and indexes them in an in-memory FAISS vector store.
- Retrieves relevant chunks for a question and asks a Groq-hosted chat model to answer using those chunks.
- Shows the answer, retrieved source excerpts, response time, and the current session's three most recent searches.

## Requirements

- Python 3.13 or newer.
- [`uv`](https://docs.astral.sh/uv/) for dependency and environment management.
- A Groq API key with access to the configured model.
- Internet access to load configured web pages, download the embedding model on first use, and call Groq.

## Setup

Run these commands from the `Document_Search_App` project directory:

```powershell
uv sync
```

Create a `.env` file in the project directory and add your Groq API key:

```dotenv
GROQ_API_KEY=your_groq_api_key
```

Keep `.env` private; do not commit it or paste the key into logs, issues, or chat. The application reads this setting through `python-dotenv`. If it is missing, startup reports that `GROQ_API_KEY` is not set.

## Run the app

The Streamlit entry-point file is currently named `stremlit_app.py`:

```powershell
uv run streamlit run stremlit_app.py
```

Open the local URL printed by Streamlit (normally `http://localhost:8501`). On startup, the app loads and indexes its configured documents. Enter a question and submit the search form. The source-documents expander displays an excerpt from each retrieved chunk.

## How it works

1. **Initialize the model** — `Config.get_llm()` creates a LangChain chat model using the `groq:` provider prefix and the `GROQ_API_KEY`.
2. **Load and split documents** — `DocumentProcessor` loads configured web pages and splits their text using `RecursiveCharacterTextSplitter`.
3. **Create the index** — `VectorStore` embeds each chunk with `sentence-transformers/all-MiniLM-L6-v2` and builds a FAISS index in memory.
4. **Build the RAG graph** — `GraphBuilder` creates a LangGraph over the `RAGState` schema, which carries the question, retrieved documents, and answer.
5. **Answer a question** — the retrieval node finds relevant chunks. The response node builds a prompt from the question and those chunks, invokes the Groq model, and stores the message text in the state.
6. **Render the result** — Streamlit displays the answer and source excerpts and adds the search to session history.

The model is configured as `groq:openai/gpt-oss-120b`. The `openai/` segment is part of the model's Groq model ID; the `groq:` prefix tells LangChain to use Groq rather than the OpenAI API.

## Configuration

Application defaults are defined in `src/document_search_app/config/config.py`:

| Setting | Current value | Purpose |
| --- | --- | --- |
| `GROQ_API_KEY` | Read from the environment / `.env` | Authenticates requests to Groq. |
| `LLM_MODEL` | `groq:openai/gpt-oss-120b` | LangChain provider and chat model identifier. |
| `EMBEDDING_MODEL` | `sentence-transformers/all-MiniLM-L6-v2` | Creates document and query embeddings. |
| `CHUNK_SIZE` | `500` | Target number of characters in each text chunk. |
| `CHUNK_OVERLAP` | `50` | Number of overlapping characters between adjacent chunks. |
| `DEFAULT_URLS` | Defined in `Config` | Web pages loaded during initialization. |

Edit `DEFAULT_URLS` to change the web pages indexed by the app. The index is created in memory during initialization rather than saved as a persistent FAISS index. The initializer is cached by Streamlit; restart the app or clear Streamlit's cache after changing initialization settings or source documents.

## Project structure

```text
Document_Search_App/
├── stremlit_app.py                         # Streamlit interface and app initialization
├── pyproject.toml                          # Project metadata and dependencies
├── uv.lock                                  # Locked dependency versions
└── src/document_search_app/
    ├── config/config.py                     # Model, embedding, chunk, and URL settings
    ├── document_ingesion/document_processor.py # Document loading and text splitting
    ├── vectorstore/vectorstore.py           # Embeddings, FAISS index, and retriever
    ├── graph_builder/graph_builder.py       # LangGraph construction and invocation
    ├── nodes/nodes.py                       # Retrieval and answer-generation nodes
    └── state/rag_state.py                   # Question, documents, and answer schema
```

## Current implementation notes

- The Streamlit interface currently initializes its source list from `Config.DEFAULT_URLS`; it does not provide a UI for uploading files or entering arbitrary sources.
- `DocumentProcessor` also checks for a `data` directory relative to the current working directory and loads PDFs from it. That check currently runs inside the loop over configured sources, so PDFs can be loaded more than once when multiple URLs are configured.
- The graph builder currently adds both a responder edge and a direct `END` edge from the retrieval node. Review this graph wiring if the response node appears not to run consistently.
- The vector index is rebuilt when initialization runs and is not persisted between app-process restarts.