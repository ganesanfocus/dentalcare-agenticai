from typing import TypedDict, Annotated, List
from langgraph.graph import StateGraph, END
from langgraph.checkpoint.memory import MemorySaver
from app.agents import triage_agent
from app.tools import (
    check_availability,
    create_appointment,
    place_cap_order,
    check_delivery_status,
    send_notification
)
from langchain_core.messages import AIMessage

class DentalState(TypedDict):
    patient_id: int
    current_sitting: int
    messages: Annotated[List, "add_messages"]
    appointment_id: int | None
    cap_order_id: str | None
    cap_type: str | None
    next_action: str
    status: str

# ==================== NODES ====================

def sitting1_node(state: DentalState):
    print("\n🦷 === SITTING 1: Manual Cleaning ===")
    result = create_appointment.invoke({
        "patient_id": state["patient_id"],
        "sitting": 1,
        "assigned_to": "PG Student Priya"
    })
    print(result)
    
    state["appointment_id"] = 1
    state["current_sitting"] = 2
    state["messages"].append(AIMessage(content="Sitting 1 completed - Manual cleaning done"))
    return state


def sitting2_node(state: DentalState):
    print("\n🦷 === SITTING 2: Root Canal + Cap Order ===")
    
    avail = check_availability.invoke({"role": "faculty"})
    print(avail)
    
    state["cap_type"] = "Normal"
    order_result = place_cap_order.invoke({"cap_type": state["cap_type"]})
    print(order_result)
    
    state["cap_order_id"] = order_result.split("Order ")[1].split(" ")[0]
    state["current_sitting"] = 3
    state["messages"].append(AIMessage(content=f"Root Canal done. {order_result}"))
    return state

def monitor_delivery_node(state: DentalState):
    print("\n⏳ === MONITORING CAP DELIVERY ===")
    if state.get("cap_order_id"):
        status = check_delivery_status.invoke({"order_id": state["cap_order_id"]})
        print(status)
        
        if "DELIVERED" in status.upper():
            send_notification.invoke({
                "patient_id": state["patient_id"],
                "message": "Your dental cap has arrived! Please confirm date for Sitting 3."
            })
            state["next_action"] = "start_sitting3"
            print("✅ Delivery confirmed → Moving to Sitting 3")
        else:
            state["next_action"] = "monitor_delivery"
    return state


def route(state: DentalState):
    action = state.get("next_action", "").lower()
    if "start_sitting1" in action:
        return "sitting1"
    elif "start_sitting2" in action:
        return "sitting2"
    elif "monitor_delivery" in action:
        return "monitor_delivery"
    elif "start_sitting3" in action:
        return "sitting3"
    elif "complete" in action or state.get("status") == "completed":
        return END
    return END   # Safety


def sitting3_node(state: DentalState):
    print("\n🦷 === SITTING 3: Cap Fitting ===")
    send_notification.invoke({
        "patient_id": state["patient_id"],
        "message": "Cap fitted successfully. Treatment completed! 🎉"
    })
    state["status"] = "completed"
    state["next_action"] = "complete"
    print("✅ FULL TREATMENT CYCLE COMPLETED!")
    return state


# ==================== BUILD GRAPH ====================

workflow = StateGraph(DentalState)

workflow.add_node("triage", triage_agent)
workflow.add_node("sitting1", sitting1_node)
workflow.add_node("sitting2", sitting2_node)
workflow.add_node("monitor_delivery", monitor_delivery_node)
workflow.add_node("sitting3", sitting3_node)

workflow.set_entry_point("triage")

# ==================== ROUTING LOGIC (Most Important Fix) ====================

def route(state: DentalState):
    action = state.get("next_action", "").lower()
    status = state.get("status", "")
    
    # FINAL STOP CONDITION
    if status == "completed":
        print("🏁 Treatment Completed - Ending Workflow")
        return END
    
    if "start_sitting1" in action:
        return "sitting1"
    elif "start_sitting2" in action:
        return "sitting2"
    elif "monitor" in action or "delivery" in action:
        return "monitor_delivery"
    elif "start_sitting3" in action:
        return "sitting3"
    
    # Safety: Prevent infinite loop
    if state.get("current_sitting") >= 3 and "delivered" in str(state.get("cap_order_id")):
        return "sitting3"
    
    return END

workflow.add_conditional_edges("triage", route)
workflow.add_edge("sitting1", "triage")
workflow.add_edge("sitting2", "monitor_delivery")
workflow.add_edge("monitor_delivery", "triage")
workflow.add_edge("sitting3", END)

graph = workflow.compile(checkpointer=MemorySaver())