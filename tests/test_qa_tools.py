from app.schemas import TestCaseRequest,FailureRequest
from app.services.qa_tools import generate_test_cases,analyze_failure,summarize_run
def test_generate_test_cases_count_and_shape():
    cases=generate_test_cases(TestCaseRequest(requirement="User can reset password",count=5))
    assert len(cases)==5 and cases[0]["id"]=="TC-001" and cases[0]["steps"]
def test_failure_triage_timeout():
    result=analyze_failure(FailureRequest(test_name="login",error_message="Request timed out"))
    assert result["category"]=="Environment / connectivity" and result["defect_draft"]["title"]
def test_run_summary():
    result=summarize_run([{"name":"a","status":"passed"},{"name":"b","status":"failed","error":"boom"}])
    assert result["total"]==2 and result["pass_rate_percent"]==50 and result["failure_details"][0]["reason"]=="boom"
