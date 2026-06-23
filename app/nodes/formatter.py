from app.schemas.state import LeaveAgentState

from app.schemas.response_schema import LeaveResponse


def formatter_node(state: LeaveAgentState):

    print("FORMATTER FILE LOADED")

    reasoning = state["reasoning_output"]

    response = LeaveResponse(
        status=reasoning["decision"],
        reason=reasoning["reason"],
        next_steps=reasoning["next_steps"]
    )

    state["final_response"] = response.model_dump()

    return state