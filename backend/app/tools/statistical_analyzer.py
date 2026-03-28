"""Custom tool — Statistical Text Analyzer.

Provides statistical metrics that help differentiate human vs AI writing.
This is a pure-computation tool; LLM reasoning happens elsewhere.
"""
import re
import math
from collections import Counter
from langchain_core.tools import tool


@tool
def analyze_statistics(text: str) -> dict:
    """Run statistical analyses on the given text and return metrics."""
    words = text.split()
    word_count = len(words)

    results = {}

    # 1. Lexical diversity (type-token ratio)
    unique_words = set(w.lower().strip(".,!?;:\"'()[]{}") for w in words)
    ttr = len(unique_words) / max(word_count, 1)
    results["lexical_diversity"] = {
        "type_token_ratio": round(ttr, 3),
        "unique_words": len(unique_words),
        "total_words": word_count,
        "ai_indicator": ttr > 0.65,
        "explanation": (
            "AI text often has artificially high lexical diversity. "
            f"TTR={ttr:.3f} ({'high — leans AI' if ttr > 0.65 else 'normal range'})."
        ),
    }

    # 2. Average word length
    avg_word_len = sum(len(w) for w in words) / max(word_count, 1)
    results["avg_word_length"] = {
        "value": round(avg_word_len, 2),
        "ai_indicator": avg_word_len > 5.5,
        "explanation": (
            "AI tends to use longer, more formal words. "
            f"Average={avg_word_len:.2f} chars."
        ),
    }

    # 3. Punctuation diversity
    punct_chars = re.findall(r"[^\w\s]", text)
    punct_counter = Counter(punct_chars)
    punct_types = len(punct_counter)
    results["punctuation_profile"] = {
        "unique_punctuation": punct_types,
        "distribution": dict(punct_counter.most_common(10)),
        "ai_indicator": punct_types < 5,
        "explanation": (
            "Human writers use varied punctuation; AI sticks to basics. "
            f"Found {punct_types} unique punctuation marks."
        ),
    }

    # 4. Sentence complexity (clauses per sentence via comma count)
    sentences = [s.strip() for s in re.split(r"[.!?]+", text) if s.strip()]
    if sentences:
        clause_counts = [s.count(",") + 1 for s in sentences]
        avg_clauses = sum(clause_counts) / len(clause_counts)
        results["sentence_complexity"] = {
            "avg_clauses_per_sentence": round(avg_clauses, 2),
            "total_sentences": len(sentences),
            "ai_indicator": 2.0 < avg_clauses < 3.5,
            "explanation": (
                "AI tends toward medium-complexity sentences (2-3 clauses). "
                f"Average={avg_clauses:.2f}."
            ),
        }

    # 5. Burstiness (variation in sentence lengths — human writing is "bursty")
    if sentences:
        lengths = [len(s.split()) for s in sentences]
        mean_l = sum(lengths) / len(lengths)
        diffs = [abs(lengths[i] - lengths[i - 1]) for i in range(1, len(lengths))]
        burstiness = sum(diffs) / max(len(diffs), 1)
        results["burstiness"] = {
            "score": round(burstiness, 2),
            "ai_indicator": burstiness < 5,
            "explanation": (
                "Human writing is 'bursty' — sentence lengths vary wildly. "
                f"Burstiness={burstiness:.2f} ({'low — leans AI' if burstiness < 5 else 'normal'})."
            ),
        }

    # 6. Readability (Flesch-Kincaid approximation)
    syllable_count = 0
    for w in words:
        w_clean = re.sub(r"[^a-zA-Z]", "", w.lower())
        vowels = "aeiou"
        count = 0
        prev_vowel = False
        for ch in w_clean:
            is_vowel = ch in vowels
            if is_vowel and not prev_vowel:
                count += 1
            prev_vowel = is_vowel
        if count == 0:
            count = 1
        syllable_count += count

    num_sentences = max(len(sentences) if sentences else 1, 1)
    fk_grade = (
        0.39 * (word_count / num_sentences)
        + 11.8 * (syllable_count / max(word_count, 1))
        - 15.59
    )
    results["readability"] = {
        "flesch_kincaid_grade": round(fk_grade, 1),
        "ai_indicator": 10 < fk_grade < 14,
        "explanation": (
            "AI typically writes at a college level (grade 10-14). "
            f"FK Grade={fk_grade:.1f}."
        ),
    }

    return results
