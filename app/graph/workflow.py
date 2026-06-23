from langgraph.graph import StateGraph, END

from app.schemas.state import LeaveAgentState

from app.nodes.retriever import retriever_node
from app.nodes.reasoner import reasoner_node
from app.nodes.formatter import formatter_node


def build_workflow():

    graph = StateGraph(LeaveAgentState)

    graph.add_node("retriever", retriever_node)

    graph.add_node("reasoner", reasoner_node)

    graph.add_node("formatter", formatter_node)

    graph.set_entry_point("retriever")

    graph.add_edge("retriever", "reasoner")

    graph.add_edge("reasoner", "formatter")

    graph.add_edge("formatter", END)

    return graph.compile()