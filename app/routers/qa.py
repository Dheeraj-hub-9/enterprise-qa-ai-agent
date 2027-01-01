from fastapi import APIRouter,Depends
from sqlalchemy.orm import Session
from app.database import get_db
from app.dependencies import get_current_user
from app.models import User
from app.schemas import TestCaseRequest,FailureRequest,RunSummaryRequest
from app.services.qa_tools import generate_test_cases,analyze_failure,summarize_run
from app.services.audit import record_event
router=APIRouter(prefix="/qa",tags=["QA Tools"])
@router.post("/generate-test-cases")
def create_test_cases(payload: TestCaseRequest,user: User=Depends(get_current_user),db: Session=Depends(get_db)):
    cases=generate_test_cases(payload); record_event(db,"qa.test_cases.generated",f"{len(cases)} cases",user.id)
    return {"count":len(cases),"test_cases":cases}
@router.post("/analyze-failure")
def failure_triage(payload: FailureRequest,user: User=Depends(get_current_user),db: Session=Depends(get_db)):
    result=analyze_failure(payload); record_event(db,"qa.failure.analyzed",payload.test_name,user.id); return result
@router.post("/summarize-run")
def run_summary(payload: RunSummaryRequest,user: User=Depends(get_current_user),db: Session=Depends(get_db)):
    result=summarize_run(payload.results); record_event(db,"qa.run.summarized",f"{result['total']} results",user.id); return result
