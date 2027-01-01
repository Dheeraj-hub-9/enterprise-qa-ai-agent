from fastapi import APIRouter,Depends
from sqlalchemy.orm import Session
from app.database import get_db
from app.dependencies import get_current_user
from app.models import User
from app.schemas import AskRequest,AskResponse
from app.agent.graph import ask_agent
from app.services.audit import record_event
router=APIRouter(prefix="/agent",tags=["AI Agent"])
@router.post("/ask",response_model=AskResponse)
def ask(payload: AskRequest,user: User=Depends(get_current_user),db: Session=Depends(get_db)):
    result=ask_agent(payload.question); record_event(db,"agent.question",payload.question[:500],user.id); return AskResponse(**result)
