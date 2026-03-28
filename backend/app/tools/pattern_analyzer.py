"""Custom tool — Linguistic Pattern Analyzer.

Examines the text for AI-typical patterns without using the LLM,
keeping responsibilities cleanly separated from the LLM-based detection.
"""
import re
import math
from langchain_core.tools import tool


@tool
def analyze_patterns(text: str) -> dict:
    """Analyze text for AI-typical linguistic patterns.

    Returns a dictionary with pattern scores and explanations.
    """
    results = {}
    sentences = [s.strip() for s in re.split(r"[.!?]+", text) if s.strip()]

    # 1. Sentence length uniformity  (AI tends to produce uniform lengths)
    if sentences:
        lengths = [len(s.split()) for s in sentences]
        mean_len = sum(lengths) / len(lengths)
        variance = sum((l - mean_len) ** 2 for l in lengths) / len(lengths) if len(lengths) > 1 else 0
        std_dev = math.sqrt(variance)
        cv = std_dev / mean_len if mean_len > 0 else 0
        uniformity_score = max(0, min(1, 1 - cv))
        results["sentence_uniformity"] = {
            "score": round(uniformity_score, 3),
            "mean_length": round(mean_len, 1),
            "std_dev": round(std_dev, 1),
            "explanation": (
                "High uniformity suggests AI-generated text. "
                f"CV={cv:.2f} (lower = more uniform)."
            ),
        }

    # 2. Transition phrase density
    transition_phrases = [
        r"\bfurthermore\b", r"\bmoreover\b", r"\badditionally\b",
        r"\bin conclusion\b", r"\bconsequently\b", r"\btherefore\b",
        r"\bhowever\b", r"\bnevertheless\b", r"\bnonetheless\b",
        r"\bin addition\b", r"\bas a result\b", r"\bon the other hand\b",
        r"\bit is worth noting\b", r"\bit is important to note\b",
        r"\bin summary\b", r"\bultimately\b", r"\bsignificantly\b",
        r"\bnotably\b", r"\bspecifically\b", r"\bdelve\b", r"\btestament\b", r"\bnavigating\b",
    ]
    word_count = len(text.split())
    transition_count = sum(
        len(re.findall(p, text, re.IGNORECASE)) for p in transition_phrases
    )
    transition_density = transition_count / max(word_count, 1) * 100
    results["transition_density"] = {
        "score": round(min(1, transition_density / 2.5), 3),  # Hyper-sensitive: 2.5% is max AI score
        "count": transition_count,
        "density_pct": round(transition_density, 2),
        "explanation": (
            "Excessive transition phrases are a hallmark of AI writing. "
            f"Found {transition_count} in {word_count} words."
        ),
    }

    # 3. Vocabulary sophistication vs. naturalness
    complex_words = [
        r"\butilize\b", r"\bfacilitate\b", r"\bimplement\b",
        r"\bleverage\b", r"\boptimize\b", r"\bstreamline\b",
        r"\benhance\b", r"\bmitigate\b", r"\bpivotal\b",
        r"\bparamount\b", r"\bcomprehensive\b", r"\brobust\b",
        r"\binnovative\b", r"\bcutting-edge\b", r"\bseamless\b",
        r"\bholistic\b", r"\bsynergy\b", r"\bparadigm\b",
        r"\bdynamic\b", r"\bcrucial\b", r"\bvital\b",
    ]
    complex_count = sum(
        len(re.findall(p, text, re.IGNORECASE)) for p in complex_words
    )
    complex_density = complex_count / max(word_count, 1) * 100
    results["vocabulary_complexity"] = {
        "score": round(min(1, complex_density / 1.5), 3),  # Hyper-sensitive: 1.5% is max AI score
        "count": complex_count,
        "density_pct": round(complex_density, 2),
        "explanation": (
            "Over-use of 'corporate' vocabulary signals AI origin. "
            f"Found {complex_count} buzzwords."
        ),
    }

    # 4. Repetitive structure detection (parallel constructions)
    if len(sentences) >= 3:
        first_words = [s.split()[0].lower() if s.split() else "" for s in sentences]
        repeated = sum(1 for i in range(1, len(first_words)) if first_words[i] == first_words[i - 1])
        repetition_ratio = repeated / max(len(sentences) - 1, 1)
        results["structural_repetition"] = {
            "score": round(repetition_ratio, 3),
            "repeated_starts": repeated,
            "explanation": (
                "AI often starts consecutive sentences the same way. "
                f"{repeated} repeated starts found."
            ),
        }

    # 5. Paragraph balance
    paragraphs = [p.strip() for p in text.split("\n\n") if p.strip()]
    if len(paragraphs) > 1:
        para_lengths = [len(p.split()) for p in paragraphs]
        para_mean = sum(para_lengths) / len(para_lengths)
        para_var = sum((l - para_mean) ** 2 for l in para_lengths) / len(para_lengths)
        para_cv = math.sqrt(para_var) / para_mean if para_mean > 0 else 0
        results["paragraph_balance"] = {
            "score": round(max(0, min(1, 1 - para_cv)), 3),
            "explanation": (
                "AI-generated content tends to have very balanced paragraph sizes. "
                f"CV={para_cv:.2f}."
            ),
        }

    return results
