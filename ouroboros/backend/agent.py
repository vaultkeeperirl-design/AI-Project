from typing import TypedDict, Annotated, Sequence
from langgraph.graph import StateGraph, START, END
import operator

# --- State ---
class AgentState(TypedDict):
    objective: str
    current_agent_code: str
    failure_vector: str
    iterations: int
    max_iterations: int
    final_report: str

# --- Nodes ---
def librarian_node(state: AgentState):
    """
    The Librarian: Scours technical documentation to find SOTA agent patterns.
    (Currently a placeholder for web scraping/GitHub CLI logic)
    """
    print(f"[Librarian] Researching patterns for objective: {state['objective']}")
    return {"failure_vector": "Scanned docs. No immediate errors."}

def architect_node(state: AgentState):
    """
    The Architect: Writes the system prompts, selects the LLM, and defines tools.
    Generates Python code for the agent.
    """
    iteration = state.get("iterations", 0) + 1
    print(f"[Architect] Building Agent_v{iteration} for objective: {state['objective']}")

    # Placeholder for generating Python code using Ollama
    generated_code = f"""
print("This is Agent v{iteration} attempting to solve: {state['objective']}")
# Simulated agent logic
    """
    return {"current_agent_code": generated_code, "iterations": iteration}

def critic_node(state: AgentState):
    """
    The Critic: Runs the built agent against benchmarks and provides a Delta Report.
    Uses the Runner to test the code in a sandbox.
    """
    code = state.get("current_agent_code", "")
    print(f"[Critic] Testing Agent Code...")

    # In a real scenario, we would use the Runner here.
    # We simulate a successful test on iteration 3 or max iterations
    iteration = state.get("iterations", 0)
    if iteration >= state.get("max_iterations", 5):
        print(f"[Critic] Max iterations reached or successful run.")
        return {"failure_vector": "success", "final_report": f"Agent stabilized after {iteration} iterations."}
    else:
        print(f"[Critic] Agent failed benchmark. Generating Failure Vector...")
        return {"failure_vector": f"Error found during test run {iteration}. Needs refinement."}

# --- Edges / Routing ---
def route_after_critic(state: AgentState):
    if state.get("failure_vector") == "success" or state.get("iterations", 0) >= state.get("max_iterations", 5):
        return END
    return "librarian"

# --- Graph Assembly ---
workflow = StateGraph(AgentState)

workflow.add_node("librarian", librarian_node)
workflow.add_node("architect", architect_node)
workflow.add_node("critic", critic_node)

workflow.add_edge(START, "librarian")
workflow.add_edge("librarian", "architect")
workflow.add_edge("architect", "critic")
workflow.add_conditional_edges("critic", route_after_critic)

# Compile the graph
agent_app = workflow.compile()

if __name__ == "__main__":
    initial_state = {
        "objective": "Build an agent that manages my stock portfolio.",
        "iterations": 0,
        "max_iterations": 3, # Hard cap for testing
        "failure_vector": "",
        "current_agent_code": "",
        "final_report": ""
    }
    print("Starting Tri-Agent Loop...")
    for output in agent_app.stream(initial_state):
        # Stream the progress
        for key, value in output.items():
             print(f"Finished node: {key}")
             print("------")
