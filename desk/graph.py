"""The weekly flow as a LangGraph StateGraph: one node per crew role or code step.

    open_week -> read_statements -> plan_visits -> analyst -> [workout, only if a borrower is red]
              -> reviewer -> apply_checks -> outlooks -> END

Each node is a DeskAgent method (desk/agent.py): the prompts, guards and checks live there, the graph
only orders them. The state carries this week only; what carries across weeks is DeskAgent.state
(state.json), not the graph. Each node is a span in the week's Langfuse trace.
"""

from __future__ import annotations

from typing import Any, TypedDict

from langgraph.graph import END, START, StateGraph


class WeekState(TypedDict, total=False):
    week: int
    desk: dict
    book: dict
    caps: Any
    feats: dict
    stmts: dict
    visits: dict
    bands: dict
    decisions: dict
    moved: dict
    filed: bool
    summary: str


NODES = ("open_week", "read_statements", "plan_visits", "analyst", "workout", "reviewer", "apply_checks", "outlooks")


def build(agent):
    def wrap(name, fn):
        def run(state: WeekState) -> dict:
            with agent.tracer.node(name, input={"week": state.get("week")}):
                return fn(state) or {}
        return run

    g = StateGraph(WeekState)
    for name in NODES:
        g.add_node(name, wrap(name, getattr(agent, f"node_{name}")))
    g.add_edge(START, "open_week")
    g.add_edge("open_week", "read_statements")
    g.add_edge("read_statements", "plan_visits")
    g.add_edge("plan_visits", "analyst")
    g.add_conditional_edges("analyst", agent.route_after_analyst, {"workout": "workout", "reviewer": "reviewer",
                                                                   "apply_checks": "apply_checks"})
    g.add_edge("workout", "reviewer")
    g.add_edge("reviewer", "apply_checks")
    g.add_edge("apply_checks", "outlooks")
    g.add_edge("outlooks", END)
    return g.compile()
