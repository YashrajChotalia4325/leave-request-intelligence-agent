from app.schemas.state import LeaveAgentState

from app.services.vector_store import load_vector_store


def retriever_node(state: LeaveAgentState):

    print("RETRIEVER FILE LOADED")

    user_query = state["user_query"]

    db = load_vector_store()

    docs = db.similarity_search(
        user_query,
        k=5
    )

    policy_context = "\n\n".join(
        doc.page_content
        for doc in docs
    )

    state["policy_context"] = policy_context

    return state