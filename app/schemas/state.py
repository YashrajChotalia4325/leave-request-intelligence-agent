from typing import TypedDict

class LeaveAgentState(TypedDict):

    user_query: str

    policy_context: str

    reasoning_output: dict

    final_response: dict