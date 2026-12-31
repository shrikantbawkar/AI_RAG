""" Vectorstore module for document embedding and retrieval """

from typing import List
from langchain_community.vectorstores import FAISS
from langchain_huggingface import HuggingFaceEmbeddings

from langchain_core.documents import Document

class VectorStore:
    """
    Manage vectorestore application for document embedding and retrieval
    """

    def __init__(self, embedding_model: str):
        """
        Initialize vectorstore

        Args:
            embedding_model: Embedding model to use for document embedding
        """
        self.embedding = HuggingFaceEmbeddings(
            model_name=embedding_model,
            model_kwargs={"device": "cpu"},
            encode_kwargs={"normalize_embeddings": True},
        )
        self.vectorstore = None
        self.retriever = None

    def create_vectorstore(self, documents: List[Document]):
        """
        Create vector store from documents
        
        Args:
            documents: List of documents to embed
        """
        self.vectorstore = FAISS.from_documents(documents, self.embedding)
        self.retriever = self.vectorstore.as_retriever()

    def create_retriever(self, documents: List[Document], k: int=4):
        """
        Create a retriever from the documents

        Args:
            documents: List of documents to create the retriever from
            k: Number of documents to retrieve
        """
        self.vectorstore = FAISS.from_documents(documents, self.embedding_model)
        self.retriever = self.vectorstore.as_retriever(search_kwargs={"k": k})

    def get_retriever(self):
        """
        Get the retriever

        Returns:
            The retriever
        """
        if self.retriever is None:
            raise ValueError("Retriever has not been created. Please call create_retriever() first.")
        return self.retriever
