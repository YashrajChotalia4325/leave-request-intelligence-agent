from pydantic import BaseModel

class LeaveResponse(BaseModel):

    status: str

    reason: str

    next_steps: str