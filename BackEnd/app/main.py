from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from fastapi import HTTPException
from typing import List, Dict, Any
import asyncio
import time
from prometheus_client import Counter, generate_latest, CONTENT_TYPE_LATEST
from app.model import summarizer
from app.cache import get as cache_get, set as cache_set
from app.db_connection import init_db, insert_summary, get_all_summaries, get_summaries
from fastapi.middleware.cors import CORSMiddleware

# --- Initialization ---
app = FastAPI(title="Summarizer Service", version="1.0.0")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], 
    allow_credentials=True,
    allow_methods=["*"],  
    allow_headers=["*"],
)
# REQUEST_COUNT = Counter("request_count", "Total API requests", ["endpoint"])


# model = None
@app.on_event("startup")
async def startup_event():
    # model = load_summarizer()
    init_db()
    print("✅ Model and database initialized")

@app.get("/health")
async def health():
    return {"status": "ok"}

@app.get("/metrics")
async def metrics():
    return JSONResponse(content=generate_latest().decode("utf-8"), media_type=CONTENT_TYPE_LATEST)

@app.post("/summarize")
async def summarize(request: Request):
    # REQUEST_COUNT.labels("/summarize").inc()

    data = await request.json()
    if "text" not in data:
        return JSONResponse(status_code=400, content={"error": "Missing 'text' field"})

    text = data["text"].strip()
    if not text:
        return JSONResponse(status_code=400, content={"error": "Empty text input"})

    # Cache check
    cached = cache_get(text)
    if cached:
        return {"summary": cached, "cached": True}

    # Perform summarization
    start = time.time()
    # summary = Summarizer.summarize_batch(model, [text])[0]
    summary = summarizer.summarize_batch([text], max_length=300, min_length=100)[0]
    duration = round(time.time() - start, 2)

    # Save to cache + DB
    cache_set(text, summary)
    ids = insert_summary(text, summary)

    return {"id":ids, "summary": summary, "cached": False, "time": duration}

@app.get("/summaries")
async def summaries(limit: int = 10):
    """Retrieve last N summaries"""
    return {"summaries": get_all_summaries(limit)}


@app.get("/get_summary/{id}")
async def get_summary(id: str) -> Dict[str, Any]:
    try:
        summaries = get_summaries(id)
        if not summaries:
            raise HTTPException(status_code=404, detail="Summary not found")
        return {"summaries": summaries}
    except Exception as e:
        
        raise HTTPException(status_code=500, detail=f"Internal server error {e}")

# Run directly
if __name__ == "__main__":
    import uvicorn
    uvicorn.run("app.main:app", host="0.0.0.0", port=8000, reload=True)

