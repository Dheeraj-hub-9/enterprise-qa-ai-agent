from pathlib import Path
from app.config import get_settings
class KnowledgeBase:
    def __init__(self): self._collection=None; self._client=None
    def _get_collection(self):
        if self._collection is None:
            import chromadb
            settings=get_settings(); Path(settings.chroma_path).mkdir(parents=True,exist_ok=True)
            self._client=chromadb.PersistentClient(path=settings.chroma_path)
            self._collection=self._client.get_or_create_collection("qa_knowledge")
        return self._collection
    def ingest(self,title: str,content: str) -> str:
        import uuid
        doc_id=str(uuid.uuid4()); self._get_collection().add(ids=[doc_id],documents=[content],metadatas=[{"title":title}])
        return doc_id
    def search(self,query: str,limit: int=4) -> list[dict]:
        collection=self._get_collection()
        if collection.count()==0: return []
        result=collection.query(query_texts=[query],n_results=min(limit,collection.count()))
        docs=result.get("documents",[[]])[0]; metas=result.get("metadatas",[[]])[0]
        return [{"content":d,"title":(m or {}).get("title","Knowledge document")} for d,m in zip(docs,metas)]
knowledge_base=KnowledgeBase()
