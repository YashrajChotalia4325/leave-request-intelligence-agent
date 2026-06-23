import json

from app.schemas.state import LeaveAgentState
from app.services.llm_service import generate_llm_response


def reasoner_node(state: LeaveAgentState):

    print("REASONER NODE EXECUTED")

    user_query = state["user_query"]
    policy_context = state["policy_context"]

    prompt = f"""
You are an HR Leave Policy Intelligence Agent.

Your job is to analyze:

1. Employee Query
2. Leave Policy Context

And return ONLY valid JSON.

EMPLOYEE QUERY:
{user_query}

POLICY CONTEXT:
{policy_context}

Return JSON in exactly this format:

{{
    "decision": "approved | denied | conditional",
    "reason": "Short explanation",
    "next_steps": "What employee should do next"
}}

Do not return markdown.
Do not return explanations.
Return only JSON.
"""

    try:

        response = generate_llm_response(prompt)

        print("\n===== LLM RESPONSE =====")
        print(response)
        print("========================\n")

        # Remove markdown wrappers if DeepSeek adds them
        response = response.replace("```json", "")
        response = response.replace("```", "")
        response = response.strip()

        parsed_response = json.loads(response)

    except Exception as e:

        print("\n===== ERROR =====")
        print(e)
        print("=================\n")

        parsed_response = {
            "decision": "conditional",
            "reason": str(e),
            "next_steps": "Please contact HR"
        }

    state["reasoning_output"] = parsed_response

    return state