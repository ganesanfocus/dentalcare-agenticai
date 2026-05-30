import streamlit as st
from app.graph import graph, DentalState
from langchain_core.messages import HumanMessage
import time

st.title("🦷 Dental College Agentic AI Demo")
st.markdown("Hands-on Agentic Workflow with Gemini")

patient_id = st.number_input("Patient ID", value=1)

if st.button("🚀 Start Full Treatment Workflow"):
    with st.spinner("Agents are working..."):
        initial_state: DentalState = {
            "patient_id": patient_id,
            "current_sitting": 1,
            "messages": [HumanMessage(content="Start Root Canal + Crown treatment")],
            "appointment_id": None,
            "cap_order_id": None,
            "cap_type": None,
            "next_action": "",
            "status": "in_progress"
        }
        
        config = {"configurable": {"thread_id": f"demo_{time.time()}"}}
        
        for output in graph.stream(initial_state, config):
            st.write("--- Step Completed ---")
            time.sleep(1)
        
        st.success("✅ Full Treatment Cycle Completed!")
        st.balloons()