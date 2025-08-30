####################################################################################################
# Agent Routs: end-points for provide some service about agent particularly roadmap design

from fastapi import APIRouter, Body
from uuid import UUID
from APP.Configration import IDs
from APP.Services.Agent_Service import communicate_with_agent

router = APIRouter(prefix="/Agent", tags=["Agent End-Points"])

@router.post(f"/{id}")
def chat_with_agent(id: UUID, student_request: str = Body(...)):
    # Validation:
    if id not in IDs:
        return {"This ID not exist in the student database"}
    # processing:
    return communicate_with_agent(id, student_request)

####################################################################################################