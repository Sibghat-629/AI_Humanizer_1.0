"""LangGraph state definition shared across all agent nodes."""
from typing import TypedDict, List, Optional, Annotated
from operator import add


class GraphState(TypedDict):
    """State flowing through the LangGraph workflow."""
    # Input
    original_text: str
    intensity: str

    # AI Detection results
    ai_score: float
    detection_details: List[dict]

    # Pattern analysis (custom tools)
    pattern_analysis: dict
    statistical_analysis: dict

    # RAG context
    rag_patterns: List[str]
    rag_count: int

    # Humanization results
    humanized_text: str
    improvements: List[str]

    # Quality check feedback loop
    quality_passed: bool
    quality_iterations: int
    quality_critique: str

    # Final
    error: Optional[str]
