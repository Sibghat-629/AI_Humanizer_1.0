"""Pydantic models for request / response schemas."""
from pydantic import BaseModel, Field
from typing import Optional, List


class HumanizeRequest(BaseModel):
    content: str = Field(
        ...,
        max_length=5000,
        description="The text content to analyze and humanize (max 5000 chars).",
    )
    intensity: Optional[str] = Field(
        default="balanced",
        description="Humanization intensity: light, balanced, or aggressive.",
    )


class DetectionDetail(BaseModel):
    category: str
    score: float
    explanation: str


class HumanizeResponse(BaseModel):
    original_text: str
    humanized_text: str
    ai_detection_score: float = Field(
        ..., ge=0, le=100, description="AI probability score 0-100"
    )
    detection_details: List[DetectionDetail]
    humanization_applied: bool
    improvements: List[str]
    word_count_original: int
    word_count_humanized: int
    rag_patterns_used: int
