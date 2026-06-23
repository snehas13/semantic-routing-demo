from fastapi import FastAPI
from app.router import SemanticRouter

app = FastAPI()
router = SemanticRouter()

@app.get("/")
def health():
    return {"status": "running"}

@app.post("/route")
def route_query(payload: dict):
    query = payload.get("query")
    result = router.route(query)
    return result