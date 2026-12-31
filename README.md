# AI RAG Projects

This repository is a workspace for multiple independent projects exploring artificial intelligence and retrieval-augmented generation (RAG). Each project lives in its own directory and can have its own dependencies, configuration, documentation, and run instructions.

The repository root is an index for those projects; it is not itself a Python application. Currently, the repository contains one project: **Document Search App**. Additional projects can be added as sibling directories without coupling their environments or dependencies.

## Projects

| Project | Description | Documentation |
| --- | --- | --- |
| [Document_Search_App](./Document_Search_App/) | Streamlit-based RAG document search using LangChain, LangGraph, Groq, Hugging Face embeddings, and FAISS. | [Project README](./Document_Search_App/README.md) |

## Repository layout

```text
AI_RAG/
├── README.md
├── .vscode/                  # Repository-level VS Code settings
└── Document_Search_App/      # Independent Streamlit RAG application
    ├── README.md              # App-specific setup and technical details
    ├── pyproject.toml         # App dependencies and Python version
    ├── uv.lock                # Locked dependency versions
    ├── stremlit_app.py        # Streamlit entry point
    ├── data/                  # Local documents used by the app
    └── src/document_search_app/
        ├── config/            # Model, document, and chunk settings
        ├── document_ingesion/ # Document loading and splitting
        ├── vectorstore/       # Embeddings and FAISS retrieval
        ├── graph_builder/     # LangGraph construction
        ├── nodes/             # Retrieval and answer-generation nodes
        └── state/             # RAG workflow state
```

## Existing project: Document Search App

The app loads web pages configured in `Config.DEFAULT_URLS`, splits the text into overlapping chunks, embeds the chunks with `sentence-transformers/all-MiniLM-L6-v2`, and indexes them in an in-memory FAISS vector store. When a user submits a question, the graph retrieves relevant chunks and passes them as context to the Groq chat model configured in the app. The Streamlit interface displays the response, source excerpts, elapsed time, and recent searches.

See the [Document Search App README](./Document_Search_App/README.md) for the full setup guide, configuration reference, workflow details, and current implementation notes.

## Run Document Search App

Run the commands from the app's directory, not the repository root:

```powershell
cd Document_Search_App
uv sync
```

Create `Document_Search_App/.env` and configure the required Groq API key:

```dotenv
GROQ_API_KEY=your_groq_api_key
```

Then launch the app:

```powershell
uv run streamlit run stremlit_app.py
```

The first startup may need internet access to load the configured pages and download the embedding model. Groq credentials are required to initialize and query the language model. Never commit `.env` files or API keys.

## Adding another project

Add each new AI/RAG project as a directory at the repository root, alongside `Document_Search_App`. Keep its code, dependencies, environment, and project-specific README inside that directory.

Recommended practices:

1. Give the project a clear directory name and a dedicated README with setup, configuration, run, and test instructions.
2. Keep dependency manifests and lockfiles inside the project that uses them. Do not install all projects' dependencies into one shared environment unless there is a deliberate shared-tooling requirement.
3. Keep credentials and local environment files out of version control. Document required variable names and provide safe placeholders or an `.env.example` file when useful.
4. Add the new project to the **Projects** table and update the repository layout above.
5. Keep this root README focused on project discovery and repository-wide guidance; put implementation details in the corresponding project's README.

## Working in the repository

- Choose the project directory you want to work on before installing dependencies or running commands.
- Follow that project's own README and dependency manager.
- Do not assume Python versions, model providers, API keys, or run commands are shared between projects.
- Keep generated environments, caches, and secrets local to the project and out of commits.