from langgraph.graph import StateGraph, END
from ..state.rag_state import RAGState
from ..nodes.nodes import RAGNodes

class GraphBuilder:
    def __init__(self, retriever, llm):
        """
        Initialize the GraphBuilder with a retriever and LLM.
        """
        self.graph = None
        self.nodes = RAGNodes(retriever, llm)

    def build_graph(self):
        """
        Build the state graph for the RAG application.
        Returns:
            The compiled state graph.
        """
        
        # Create a state graph for the RAG application
        builder = StateGraph(RAGState)

        # Add nodes
        builder.add_node("retriever", self.nodes.retrieve_docs)
        builder.add_node("responder", self.nodes.generate_answer)

        # Set entry point for the graph
        builder.set_entry_point("retriever")

        # Add edges between nodes
        builder.add_edge("retriever", "responder")
        builder.add_edge("retriever", END)

        # Compile Graph
        self.graph = builder.compile()

        return self.graph

    def run_graph(self, question: str):
        """
        Run the state graph with the provided question.
        Args:
            question (str): The question to process through the graph.
        Returns:
            RAGState: The final state after processing through the graph.
        """
        if self.graph is None:
            print("Graph has not been built. Calling build_graph() first.")
            self.build_graph()

        # Initialize the state with the provided question
        initial_state = RAGState(question=question)

        # Run the graph starting from the initial state
        final_state = self.graph.invoke(initial_state)

        return final_state