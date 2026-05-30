from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import HumanMessage
from app.config import Config

llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    google_api_key=Config.GOOGLE_API_KEY,
    temperature=0.2
)

def triage_agent(state):
    prompt = f"""You are a strict Dental Hospital Workflow Coordinator.

Current State:
- Current Sitting: {state.get('current_sitting')}
- Status: {state.get('status')}
- Has Cap Order: {state.get('cap_order_id') is not None}

Decision Rules (follow strictly):
- If current_sitting == 1 → return "start_sitting1"
- If current_sitting == 2 → return "start_sitting2"
- If current_sitting == 3 and cap delivered → return "start_sitting3"
- If status == "completed" → return "complete"

Reply with **only** one exact phrase: start_sitting1, start_sitting2, monitor_delivery, start_sitting3, complete
"""

    response = llm.invoke([HumanMessage(content=prompt)])
    state["next_action"] = response.content.strip().lower()
    print(f"🤖 Triage decided: {state['next_action']}")
    return state