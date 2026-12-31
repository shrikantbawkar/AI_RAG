# This module is for loading and processing the Document

from typing import List
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_core.documents import Document

from typing import List, Union
from pathlib import Path
from langchain_community.document_loaders import (
    WebBaseLoader,
    PyPDFLoader,
    TextLoader,
    PyPDFDirectoryLoader
)

class DocumentProcessor:
    """
    Handles loading and processing the Document
    """

    def __init__(self, chunk_size: int=500, chunk_overlap: int=50):
        """
        Initialize document processor

        Args: 
            chunk_size: Size of the chunks 
            chunk_overlap: overlap between chunks
        """

        self.chunk_size=chunk_size
        self.chunk_overlap=chunk_overlap

        self.splitter = RecursiveCharacterTextSplitter(
            chunk_size=chunk_size,
            chunk_overlap=chunk_overlap
        )

    def load_from_url(self, url: str) -> List[Document]:
        """Load document from URLs"""
        print("@@@@@@@ WebBaseLoader @@@@@@@@@@")
        print(url)
        loader=WebBaseLoader(url)
        print(loader)
        return loader.load()

    def load_from_pdf_directory(self, directory: Union[str, Path]) -> List[Document]:
        """Load document from all PDFs inside the directory"""
        
        print("@@@@@@@ PyPDFDirectoryLoader @@@@@@@@@@")
        print(directory)
        loader=PyPDFDirectoryLoader(str(directory))
        print(loader)

        return loader.load()

    def load_from_txt(self, file_path: Union[str, Path]) -> List[Document]:
        """Load document from TXT file"""
        print("@@@@@@@ TextLoader @@@@@@@@@@")
        print(file_path)
        loader=TextLoader(str(file_path), encoding="utf-8")
        print(loader)
        return loader.load()

    def load_from_pdf(self, file_path: Union[str, Path]) -> List[Document]:
        """Load document from PDF file"""
        print("@@@@@@@ PyPDFLoader @@@@@@@@@@")
        print(file_path)
        loader=PyPDFLoader(str(file_path))
        print(loader)
        return loader.load()

    def load_documents(self, sources: List[str]) -> List[Document]:
        """
        Load the documents from URLs, PDF Directories, PDF File, TXT File

        Args: 
            sources: List of URLs, PDF Directory paths, TXT file path

        Returns: 
            List of loaded doccuments 
        """

        docs: List[Document] = []
        for src in sources:
            if src.startswith("https://") or src.startswith("http://"):
                docs.extend(self.load_from_url(src))

            path = Path("data")
            # if path.is_dir():
                # docs.extend(self.load_from_pdf_directory(path))
            if path.is_dir():
                for pdf_file in Path("data").glob("*.pdf"):
                    docs.extend(self.load_from_pdf(pdf_file))
                for txt_file in Path("data").glob("*.txt"):
                    docs.extend(self.load_from_txt(txt_file))
            else:
                raise ValueError(
                    f"Unsupported source type: {src}"
                    "USe URL, .txt file, or PDF directory"
                )

        return docs

    def split_documents(self, documents: List[Document]) -> List[Document]:
        """
        Split the documents into chunks

        Args: 
            documents: List of loaded doccuments 

        Returns: 
            List of splitted doccuments 
        """

        return self.splitter.split_documents(documents)

    def process_urls(self, urls: List[str]) -> List[Document]:
        """
        Process the documents from URLs

        Args: 
            urls: List of URLs

        Returns: 
            List of processed doccuments 
        """

        docs = self.load_documents(urls)
        return self.split_documents(docs)
