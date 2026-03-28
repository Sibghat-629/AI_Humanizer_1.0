"""API routes for the Content Humanizer."""
from fastapi import APIRouter, HTTPException
from app.models import HumanizeRequest, HumanizeResponse, DetectionDetail
from app.agents.graph import humanizer_graph
from app.config import MAX_CONTEXT_WINDOW

router = APIRouter(prefix="/api", tags=["humanizer"])


@router.post("/humanize", response_model=HumanizeResponse)
async def humanize_content(request: HumanizeRequest):
    """Analyze content for AI patterns and optionally humanize it."""

    if len(request.content.strip()) < 50:
        raise HTTPException(
            status_code=400,
            detail="Text must be at least 50 characters for meaningful analysis.",
        )

    if len(request.content) > MAX_CONTEXT_WINDOW:
        raise HTTPException(
            status_code=400,
            detail=f"Text exceeds the {MAX_CONTEXT_WINDOW}-character context window.",
        )

    # Run the LangGraph workflow
    initial_state = {
        "original_text": request.content,
        "intensity": request.intensity or "balanced",
        "ai_score": 0.0,
        "detection_details": [],
        "pattern_analysis": {},
        "statistical_analysis": {},
        "rag_patterns": [],
        "rag_count": 0,
        "humanized_text": "",
        "improvements": [],
        "quality_passed": False,
        "quality_iterations": 0,
        "quality_critique": "",
        "error": None,
    }

    try:
        result = humanizer_graph.invoke(initial_state)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Processing error: {str(e)}")

    ai_score = result.get("ai_score", 0.0)
    humanized = result.get("humanized_text", "")
    humanization_applied = bool(humanized and ai_score > 30)

    # Build detection details
    details = []
    for d in result.get("detection_details", []):
        if isinstance(d, dict):
            details.append(
                DetectionDetail(
                    category=d.get("category", "unknown"),
                    score=float(d.get("score", 0)),
                    explanation=d.get("explanation", ""),
                )
            )

    return HumanizeResponse(
        original_text=request.content,
        humanized_text=humanized if humanization_applied else request.content,
        ai_detection_score=min(max(ai_score, 0), 100),
        detection_details=details,
        humanization_applied=humanization_applied,
        improvements=result.get("improvements", []),
        word_count_original=len(request.content.split()),
        word_count_humanized=len(
            (humanized if humanization_applied else request.content).split()
        ),
        rag_patterns_used=result.get("rag_count", 0),
    )


@router.get("/health")
async def health_check():
    """Health check endpoint."""
    return {"status": "healthy", "service": "Content Humanizer API"}
