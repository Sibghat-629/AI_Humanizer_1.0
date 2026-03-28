"""Humanizer agent node — rewrites AI-flagged content using RAG patterns + Groq LLM."""
from langchain_groq import ChatGroq
from langchain_core.messages import SystemMessage, HumanMessage
from app.config import GROQ_API_KEY, GROQ_MODEL
from app.rag.retriever import retrieve_humanization_patterns
from app.agents.state import GraphState
import json


def run_humanizer(state: GraphState) -> dict:
    """LangGraph node: rewrite content to sound human.

    1. Retrieve relevant human-writing patterns via Agentic RAG.
    2. Feed patterns + original text + detection insights to Groq LLM.
    3. LLM rewrites the content applying retrieved patterns.
    """
    text = state["original_text"]
    ai_score = state.get("ai_score", 50.0)
    detection_details = state.get("detection_details", [])
    intensity = state.get("intensity", "balanced")
    critique = state.get("quality_critique", "")

    # ── Step 1: Agentic RAG — retrieve relevant patterns ──
    patterns = retrieve_humanization_patterns(text, top_k=6)

    # ── Step 2: Build prompt with RAG context ──
    intensity_guidance = {
        "light": (
            "Make minimal changes. Fix only the most obvious AI tells like: "
            "rigidly uniform sentence lengths, excessive transition words ('Furthermore'), and repetitive structures. "
            "Keep the vocabulary professional and preserve the original tone exactly."
        ),
        "balanced": (
            "Rewrite for natural flow and clarity. Break up overly structured paragraphs, vary sentence lengths dramatically, "
            "and replace formal buzzwords with straightforward, professional language. "
            "Do NOT force slang or extreme colloquialisms; aim for the clear, direct voice of an experienced human writer."
        ),
        "aggressive": (
            "Perform a profound rewrite to make this read like a highly opinionated blog post or casual essay. "
            "Use sentence fragments, rhetorical questions, and occasional conversational phrasing. "
            "Even here, avoid cringeworthy AI tropes like 'Let's dive in' — it must sound like a real, raw human."
        ),
    }

    llm = ChatGroq(
        api_key=GROQ_API_KEY,
        model_name=GROQ_MODEL,
        temperature=0.85,  # Increased for more natural variance
    )

    system_prompt = f"""You are an expert human editor. Your job is to rewrite AI-generated text so that it genuinely reads like it was written by a real, highly capable human (like a seasoned journalist or experienced engineer).

## Your Mission
Rewrite the provided text so it easily passes both human scrutiny and AI detectors. Apply the human writing patterns provided below.

## Intensity: {intensity.upper()}
{intensity_guidance.get(intensity, intensity_guidance['balanced'])}

## Human Writing Patterns to Apply
{chr(10).join(f'- {p}' for p in patterns)}

## CRITICAL ANTI-PATTERNS (DO NOT USE THESE)
AI models often overcompensate when "trying to sound human" by using cringeworthy colloquialisms. YOU MUST ABSOLUTELY AVOID THESE AT ALL COSTS:
- Do NOT use forced conversational hooks like "Let's dive in", "In the realm of", "Picture this", "Ah,", "Imagine", "Buckle up".
- Do NOT use overly enthusiastic or theatrical transitions like "But wait, there's more!" or "Surprise!".
- Do NOT use typical AI buzzwords: "Unlock", "Synergy", "Tapestry", "Crucial", "Vital", "Delve", "Leverage", "Revolutionize", "Navigate", "Testament", "Beacon".
- Do NOT start sentences with "Furthermore", "Moreover", "Additionally", "In conclusion".
- Do NOT use a perfectly symmetrical paragraph structure.

## Rules
1. Preserve ALL factual information and key points from the original.
2. Keep approximately the same word count (±15%).
3. Do NOT add disclaimers, meta-commentary, or mention that you're rewriting.
4. Write clearly, directly, and naturally. A real human doesn't try hard to "sound human" — they just explain things clearly, with occasional natural imperfections.
5. Return ONLY the rewritten text, nothing else.
"""

    detection_context = ""
    if detection_details:
        detection_context = "\n## AI Patterns Detected (fix these)\n"
        for d in detection_details[:5]:
            if isinstance(d, dict):
                detection_context += f"- {d.get('category', 'unknown')}: {d.get('explanation', '')}\n"

    critique_context = ""
    if critique:
        critique_context = f"\n## CRITIQUE FROM PREVIOUS ATTEMPT (CRITICAL)\nThe previous rewrite was rejected for these reasons: {critique}\nYou MUST fix these exact issues.\n"

    human_prompt = f"""{detection_context}{critique_context}
## Original Text (AI Score: {ai_score:.0f}%)
{text}

Rewrite this text to sound genuinely human-written:"""

    response = llm.invoke([
        SystemMessage(content=system_prompt),
        HumanMessage(content=human_prompt),
    ])

    humanized = response.content.strip()

    # Build improvements list
    improvements = []
    for p in patterns:
        if "Category:" in p:
            cat = p.split("Category:")[1].split("\n")[0].strip()
            improvements.append(f"Applied: {cat}")

    return {
        "humanized_text": humanized,
        "rag_patterns": patterns,
        "rag_count": len(patterns),
        "improvements": improvements,
    }


def run_quality_check(state: GraphState) -> dict:
    """LangGraph node: verify the humanized text quality.

    Quick LLM check to ensure the rewrite preserved meaning and sounds human.
    """
    original = state["original_text"]
    humanized = state.get("humanized_text", "")
    iterations = state.get("quality_iterations", 0)

    if iterations >= 3:
        return {"quality_passed": True, "quality_iterations": iterations}

    llm = ChatGroq(
        api_key=GROQ_API_KEY,
        model_name=GROQ_MODEL,
        temperature=0.1,
    )

    prompt = f"""Compare these two texts and answer with ONLY a JSON object:
- "meaning_preserved": true/false (are all key facts intact?)
- "sounds_human": true/false (does the rewrite sound naturally human, or does it use cringy AI formatting/buzzwords like "Let's dive in", "Furthermore", or "Synergy"?)
- "quality_score": 1-10
- "critique": string (if sounds_human is false, write 1-2 sentences explaining EXACTLY which AI buzzwords, tones, or structural issues remain so the writer can fix them. If passed, leave empty.)

## Original
{original[:2000]}

## Rewritten
{humanized[:2000]}

Return ONLY valid JSON."""

    response = llm.invoke([HumanMessage(content=prompt)])

    try:
        result = json.loads(response.content.strip())
        passed = (
            result.get("meaning_preserved", False)
            and result.get("sounds_human", False)
            and result.get("quality_score", 0) >= 7
        )
        critique = result.get("critique", "")
    except json.JSONDecodeError:
        passed = True  # Don't block on parse failure
        critique = ""

    return {
        "quality_passed": passed,
        "quality_iterations": iterations + 1,
        "quality_critique": critique,
    }
