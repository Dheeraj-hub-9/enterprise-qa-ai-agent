from typing import TypedDict
from langgraph.graph import StateGraph, END
from app.config import get_settings
from app.services.rag import knowledge_base
class AgentState(TypedDict):
    question: str
    context: str
    answer: str
    sources: list[str]
def retrieve(state: AgentState) -> AgentState:
    docs=knowledge_base.search(state["question"],limit=4)
    return {"context":"\n\n".join(d["content"] for d in docs),"sources":[d["title"] for d in docs]}
def fallback(state: AgentState) -> str:
    if state["context"]:
        return "Relevant QA knowledge-base material:\n\n"+state["context"][:5000]+"\n\nVerify against current acceptance criteria."
    return "I can assist with test design, failure triage, defect drafting, and test-run analysis. Provide acceptance criteria or test output. No test execution has been performed."
def respond(state: AgentState) -> AgentState:
    settings=get_settings()
    if not settings.openai_api_key: return {"answer":fallback(state)}
    try:
        from langchain_openai import ChatOpenAI
        from langchain_core.messages import SystemMessage,HumanMessage
        model=ChatOpenAI(model=settings.llm_model,api_key=settings.openai_api_key,temperature=0.1)
        system=("You are an enterprise QA engineering assistant. Distinguish facts from hypotheses; never claim tests were executed; recommend reproducible validation; never expose secrets. Retrieved context:\n"+state["context"])
        result=model.invoke([SystemMessage(content=system),HumanMessage(content=state["question"])])
        return {"answer":str(result.content)}
    except Exception as exc:
        return {"answer":f"LLM provider unavailable ({type(exc).__name__}); local fallback:\n\n"+fallback(state)}
def build_graph():
    graph=StateGraph(AgentState); graph.add_node("retrieve",retrieve); graph.add_node("respond",respond)
    graph.set_entry_point("retrieve"); graph.add_edge("retrieve","respond"); graph.add_edge("respond",END)
    return graph.compile()
qa_agent=build_graph()
def ask_agent(question: str) -> dict:
    result=qa_agent.invoke({"question":question,"context":"","answer":"","sources":[]})
    return {"answer":result["answer"],"sources":result.get("sources",[])}
