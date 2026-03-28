"""LangGraph workflow definition — wires detection, humanization and quality check."""
from langgraph.graph import StateGraph, END
from app.agents.state import GraphState
from app.agents.detector import run_detection
from app.agents.humanizer import run_humanizer, run_quality_check


def should_humanize(state: GraphState) -> str:
    """Conditional edge: humanize only if AI score > 10%."""
    if state.get("ai_score", 0) > 10:
        return "humanize"
    return "skip"


def quality_gate(state: GraphState) -> str:
    """Conditional edge: loop back to humanizer if quality check failed."""
    if state.get("quality_passed", False):
        return "done"
    return "retry"


def build_graph() -> StateGraph:
    """Construct and compile the LangGraph workflow.

    Flow:
      input_validation → ai_detection ─┬─ (score>30) → humanize → quality_check ─┬─ (pass) → END
                                        │                                          └─ (fail) → humanize
                                        └─ (score≤30) → END
    """
    workflow = StateGraph(GraphState)

    # ── Nodes ──
    workflow.add_node("ai_detection", run_detection)
    workflow.add_node("humanize", run_humanizer)
    workflow.add_node("quality_check", run_quality_check)

    # ── Edges ──
    workflow.set_entry_point("ai_detection")

    workflow.add_conditional_edges(
        "ai_detection",
        should_humanize,
        {
            "humanize": "humanize",
            "skip": END,
        },
    )

    workflow.add_edge("humanize", "quality_check")

    workflow.add_conditional_edges(
        "quality_check",
        quality_gate,
        {
            "done": END,
            "retry": "humanize",
        },
    )

    return workflow.compile()


# Pre-compiled graph singleton
humanizer_graph = build_graph()
