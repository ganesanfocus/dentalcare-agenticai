from langchain_core.tools import tool
import time
from data.dummy_data import patients, appointments, cap_orders

@tool
def check_availability(role: str) -> str:
    """Check availability of PG Student or Faculty for dental procedures."""
    if role.lower() == "student":
        return "PG Student Priya is available on 2026-06-02 for Sitting 2."
    elif role.lower() == "faculty":
        return "Dr. Kumar (Faculty) is available on 2026-06-05 and 2026-06-12."
    return "No availability found for the requested role."


@tool
def create_appointment(patient_id: int, sitting: int, assigned_to: str) -> str:
    """Create a new appointment for a specific sitting."""
    app_id = len(appointments) + 1
    appointments[app_id] = {
        "patient_id": patient_id,
        "sitting": sitting,
        "assigned": assigned_to,
        "status": "scheduled"
    }
    return f"Appointment {app_id} created successfully for Sitting {sitting} with {assigned_to}."


@tool
def place_cap_order(cap_type: str) -> str:
    """Place order for dental cap to merchant (Normal or Special)."""
    order_id = f"ORD-{int(time.time())}"
    days = 5 if cap_type.lower() == "normal" else 10
    cap_orders[order_id] = {"status": "ordered", "type": cap_type, "days": days}
    return f"Order {order_id} placed for {cap_type} cap. Expected delivery in {days} days."


@tool
def check_delivery_status(order_id: str) -> str:
    """Check the delivery status of the ordered dental cap."""
    if order_id in cap_orders:
        cap_orders[order_id]["status"] = "delivered"
        return f"✅ Cap {order_id} is now DELIVERED and ready for Sitting 3!"
    return "Order not found."


@tool
def send_notification(patient_id: int, message: str) -> str:
    """Send WhatsApp or Email notification to the patient."""
    patient = patients.get(patient_id, {"name": "Patient"})
    print(f"\n📱 [WHATSAPP] To {patient['name']} ({patient.get('phone', 'N/A')}): {message}")
    return "Notification sent successfully."