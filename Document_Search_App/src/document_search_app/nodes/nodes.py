"""
This is NOT with react agent. 
This is a simple RAG workflow with two nodes: retrieve_docs and generate_answer. 
The first node retrieves documents based on the question, 
and the second node generates an answer based on the retrieved documents and the question.
""" 

from ..state.rag_state import RAGState

class RAGNodes:
    def __init__(self, retriever, llm):
        """
        Initialize the RAGNodes with a retriever and LLM.
        """
        self.retriever = retriever
        self.llm = llm

    def retrieve_docs(self, state: RAGState):
        """
        Retrieve documents based on the question in the state.
        Args:
            state (RAGState): The current state containing the question.
        Returns:
            RAGState: Updated state with retrieved documents.
        """
        # Use the retriever to get documents based on the question
        documents = self.retriever.invoke(state.question)
        state.documents = documents

        return RAGState(
            question=state.question,
            documents=documents
        )

    def generate_answer(self, state: RAGState):
        """
        Generate an answer based on the retrieved documents and question.
        Args:
            state (RAGState): The current state containing the question and documents.
        Returns:
            RAGState: Updated state with the generated answer.
        """

        # prepare context for LLM
        context = "\n\n".join([doc.page_content for doc in state.documents])

        # prepare prompt
        prompt = f""" Answer the question based on the context below. If the answer is not contained within the context, say "I don't know".
        Context: {context}
        
        Question: {state.question}"""

        # Use the LLM to generate an answer based on the documents and question
        answer = self.llm.invoke(prompt).content
        state.answer = answer
        return RAGState(
            question=state.question,
            documents=state.documents,
            answer=answer
        )
