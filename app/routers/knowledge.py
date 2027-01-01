from fastapi import APIRouter,Depends
from sqlalchemy.orm import Session
from app.database import get_db
from app.dependencies import get_current_user
from app.models import User
from app.schemas import IngestRequest
from app.services.rag import knowledge_base
from app.services.audit import record_event
router=APIRouter(prefix="/knowledge",tags=["RAG Knowledge Base"])
@router.post("/ingest")
def ingest(payload: IngestRequest,user: User=Depends(get_current_user),db: Session=Depends(get_db)):
    doc_id=knowledge_base.ingest(payload.title,payload.content); record_event(db,"knowledge.ingested",f"{payload.title}:{doc_id}",user.id)
    return {"id":doc_id,"title":payload.title,"status":"indexed"}
@router.get("/search")
def search(q: str,user: User=Depends(get_current_user)):
    return {"query":q,"results":knowledge_base.search(q)}
