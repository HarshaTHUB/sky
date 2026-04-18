from typing import TypedDict, Annotated
from langgraph.graph import StateGraph, END

class ATSState(TypedDict):
    resume: str
    jd: str
    ats_score: float
    decision: str
    reasoning: str

def build_ats_graph(agent):
    graph = StateGraph(ATSState)

    async def process(state):
        # The agent returns a dict which updates the state
        result = await agent.run(state["resume"], state["jd"])
        return {
            "ats_score": result["ats_score"],
            "decision": result["decision"],
            "reasoning": result["reasoning"]
        }

    graph.add_node("process", process)
    graph.set_entry_point("process")
    graph.add_edge("process", END)

    return graph.compile()
