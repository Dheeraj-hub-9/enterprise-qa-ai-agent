from pydantic import BaseModel, EmailStr, Field
class UserCreate(BaseModel):
    email: EmailStr
    password: str = Field(min_length=10,max_length=128)
class UserLogin(BaseModel):
    email: EmailStr
    password: str
class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"
    expires_in: int
class AskRequest(BaseModel):
    question: str = Field(min_length=3,max_length=8000)
class AskResponse(BaseModel):
    answer: str
    sources: list[str] = []
    workflow: str = "qa_agent"
class TestCaseRequest(BaseModel):
    requirement: str = Field(min_length=5,max_length=8000)
    count: int = Field(default=8,ge=1,le=30)
class FailureRequest(BaseModel):
    test_name: str
    error_message: str
    expected: str | None = None
    actual: str | None = None
class RunSummaryRequest(BaseModel):
    results: list[dict] = Field(min_length=1,max_length=1000)
class IngestRequest(BaseModel):
    title: str = Field(min_length=1,max_length=200)
    content: str = Field(min_length=20,max_length=50000)
