"""AI Detection agent node — uses Groq LLM + custom tools to score content."""
from langchain_groq import ChatGroq
from langchain_core.messages import SystemMessage, HumanMessage
from app.config import GROQ_API_KEY, GROQ_MODEL
from app.tools.pattern_analyzer import analyze_patterns
from app.tools.statistical_analyzer import analyze_statistics
from app.agents.state import GraphState
import json


def run_detection(state: GraphState) -> dict:
    """LangGraph node: detect how likely the text is AI-generated.

    1. Run custom tools (pattern + statistical analysis).
    2. Feed tool outputs to Groq LLM for a holistic AI-probability score.
    """
    text = state["original_text"]

    # ── Step 1: Custom tool analysis (no LLM needed) ──
    pattern_results = analyze_patterns.invoke({"text": text})
    stat_results = analyze_statistics.invoke({"text": text})

    # ── Step 2: LLM interprets tool outputs ──
    llm = ChatGroq(
        api_key=GROQ_API_KEY,
        model_name=GROQ_MODEL,
        temperature=0.1,
    )

    system_prompt = """You are an extremely strict, uncompromising AI content detection analyst.
You will receive:
1. The original text to analyze
2. Pattern analysis results (linguistic patterns)
3. Statistical analysis results (text metrics)

Your job is to identify even MINIMAL traces of AI generation. If the text has ANY of the following:
- Overly uniform sentence lengths
- "Corporate" transition words like "Furthermore", "Delve", "Leverage", "Synergy", "Tapestry"
- Perfectly balanced paragraph structures
- Lack of genuine human imperfections, hedging, or burstiness
YOU MUST SCORE IT HIGHLY (> 60%). 

Do not give the benefit of the doubt. If it reads like generic internet copy, it is AI.

Based on ALL inputs provide your assessment as a JSON object with:
- "ai_score": float 0-100 (probability the text is AI-generated)
- "details": list of objects with "category", "score" (0-1), "explanation"
- "summary": one-sentence overall assessment

IMPORTANT: Return ONLY valid JSON, no markdown fences, no extra text."""

    human_prompt = f"""## Text to Analyze
{text[:3000]}

## Pattern Analysis
{json.dumps(pattern_results, indent=2)}

## Statistical Analysis
{json.dumps(stat_results, indent=2)}

Provide your AI detection assessment as JSON."""

    response = llm.invoke([
        SystemMessage(content=system_prompt),
        HumanMessage(content=human_prompt),
    ])

    # Parse LLM response
    try:
        result = json.loads(response.content.strip())
    except json.JSONDecodeError:
        # Fallback: compute from tool scores
        tool_scores = []
        for v in pattern_results.values():
            if isinstance(v, dict) and "score" in v:
                tool_scores.append(v["score"])
        avg = sum(tool_scores) / max(len(tool_scores), 1)
        result = {
            "ai_score": round(avg * 100, 1),
            "details": [
                {
                    "category": "pattern_analysis",
                    "score": avg,
                    "explanation": "Score derived from pattern analysis tools.",
                }
            ],
            "summary": "Assessment based on pattern analysis.",
        }

    return {
        "ai_score": result.get("ai_score", 50.0),
        "detection_details": result.get("details", []),
        "pattern_analysis": pattern_results,
        "statistical_analysis": stat_results,
    }
