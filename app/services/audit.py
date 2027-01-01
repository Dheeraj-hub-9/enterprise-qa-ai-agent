from sqlalchemy.orm import Session
from app.models import AuditEvent
def record_event(db: Session,event_type: str,detail: str="",user_id: int|None=None):
    db.add(AuditEvent(user_id=user_id,event_type=event_type,detail=detail[:4000])); db.commit()
