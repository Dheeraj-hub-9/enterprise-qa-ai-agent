import logging
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.config import get_settings
from app.database import Base, engine
from app.routers import auth, qa, agent, knowledge
settings = get_settings()
logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(name)s %(message)s")
logger = logging.getLogger("qa-agent")
Base.metadata.create_all(bind=engine)
app = FastAPI(title=settings.app_name, version="1.0.0", description="Enterprise QA AI Agent API")
app.add_middleware(CORSMiddleware, allow_origins=settings.allowed_origins, allow_credentials=True, allow_methods=["GET","POST"], allow_headers=["Authorization","Content-Type"])
app.include_router(auth.router); app.include_router(qa.router); app.include_router(agent.router); app.include_router(knowledge.router)
@app.get("/health", tags=["Operations"])
def health():
    return {"status":"ok","service":settings.app_name,"environment":settings.environment}
@app.get("/", include_in_schema=False)
def root():
    return {"message":"Enterprise QA AI Agent is running","docs":"/docs"}
