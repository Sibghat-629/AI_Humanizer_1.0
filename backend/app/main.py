"""Content Humanizer — FastAPI entry point."""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager
from app.routes.humanizer import router as humanizer_router
from app.rag.vectorstore import seed_patterns


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Startup / shutdown lifecycle."""
    # Seed vector store on startup
    count = seed_patterns()
    print(f"✅ ChromaDB seeded with {count} human-writing patterns")
    yield
    print("🛑 Shutting down Content Humanizer API")


app = FastAPI(
    title="Content Humanizer API",
    description="Detect AI-generated content and humanize it using LangGraph + Agentic RAG + Groq",
    version="1.0.0",
    lifespan=lifespan,
)

# CORS for React frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(humanizer_router)


@app.get("/")
async def root():
    return {
        "message": "Content Humanizer API",
        "docs": "/docs",
        "version": "1.0.0",
    }
