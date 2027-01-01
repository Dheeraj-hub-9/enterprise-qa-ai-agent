from collections import Counter
from app.schemas import TestCaseRequest,FailureRequest
def generate_test_cases(payload: TestCaseRequest) -> list[dict]:
    req=payload.requirement.strip()
    scenarios=[
      ("Happy path","P1",["Prepare valid user and test data","Open the relevant application flow","Submit valid inputs"]),
      ("Required-field validation","P1",["Open the application flow","Leave mandatory fields empty","Submit the form"]),
      ("Boundary values","P2",["Identify min/max accepted values","Submit values at and beyond each boundary"]),
      ("Invalid input","P1",["Enter malformed or unsupported values","Submit the form"]),
      ("Authorization","P1",["Sign in without required permission","Attempt the protected operation"]),
      ("Persistence","P2",["Complete the operation","Refresh or reopen the record","Verify saved values"]),
      ("Duplicate submission","P2",["Submit the same request twice","Inspect records and feedback"]),
      ("Recovery","P2",["Simulate a recoverable service/network failure","Retry the operation"])]
    cases=[]
    for i in range(payload.count):
        name,priority,steps=scenarios[i%len(scenarios)]
        cases.append({"id":f"TC-{i+1:03d}","title":f"{name}: {req[:72]}","preconditions":["Application is available","Test account and data are prepared"],"steps":steps,"expected_result":f"The system handles the {name.lower()} scenario correctly and preserves data integrity.","priority":priority})
    return cases
def analyze_failure(payload: FailureRequest) -> dict:
    msg=payload.error_message.lower()
    if any(x in msg for x in ("timeout","timed out","connection")): category,cause,next_step="Environment / connectivity","Service latency, network instability, or unavailable dependency.","Check service health, network traces, retry behavior, and server logs."
    elif any(x in msg for x in ("assert","expected","actual","not equal")): category,cause,next_step="Product behavior / assertion","Observed output differs from expectation; requirement or implementation may have changed.","Validate acceptance criteria and reproduce manually before changing the assertion."
    elif any(x in msg for x in ("401","403","unauthorized","forbidden")): category,cause,next_step="Authentication / authorization","Expired credentials, missing role, or incorrect permission mapping.","Verify token expiry, test-user role, and authorization policy."
    elif any(x in msg for x in ("500","internal server","exception")): category,cause,next_step="Application / server error","Unhandled exception or downstream service failure.","Correlate request ID with application logs and inspect dependencies."
    else: category,cause,next_step="Needs investigation","The error does not match a known signature.","Capture stack trace, request/response, environment, and reproducible steps."
    return {"test_name":payload.test_name,"category":category,"likely_cause":cause,"expected":payload.expected,"actual":payload.actual,"error":payload.error_message,"recommended_next_step":next_step,"defect_draft":{"title":f"[{category}] {payload.test_name} failed","description":f"Error: {payload.error_message}\nExpected: {payload.expected or 'Not supplied'}\nActual: {payload.actual or 'Not supplied'}\nSuggested investigation: {next_step}","severity":"Major" if category in ("Application / server error","Authentication / authorization") else "Normal"}}
def summarize_run(results: list[dict]) -> dict:
    counts=Counter(str(x.get("status","unknown")).lower() for x in results); total=len(results)
    passed=counts.get("passed",0)+counts.get("pass",0); failed=counts.get("failed",0)+counts.get("fail",0); skipped=counts.get("skipped",0)+counts.get("skip",0)
    return {"total":total,"passed":passed,"failed":failed,"skipped":skipped,"unknown":total-passed-failed-skipped,"pass_rate_percent":round(passed/total*100,2) if total else 0,"status_breakdown":dict(counts),"failure_details":[{"test":x.get("name") or x.get("test_name") or f"Test {i+1}","reason":x.get("error") or x.get("message") or "No failure reason supplied"} for i,x in enumerate(results) if str(x.get("status","")).lower() in ("failed","fail")]}
