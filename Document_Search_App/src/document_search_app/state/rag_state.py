"""RAG State definition for Langgraph"""


from typing import List
from pydantic import BaseModel
from langchain_core.documents import Document

class RAGState(BaseModel):
    """
    RAG State definition for Langgraph
    """

    question: str
    documents: List[Document] = []
    answer: str = ""
