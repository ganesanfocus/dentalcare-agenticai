import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

import streamlit as st
from app.graph import graph, DentalState
from langchain_core.messages import HumanMessage
import time

st.set_page_config(page_title="Dental Agentic AI", page_icon="🦷", layout="wide")

st.title("🦷 Dental College Hospital - Agentic AI Demo")
st.markdown("**Interactive Agentic Workflow with Gemini**")

patient_id = st.number_input("Patient ID", min_value=1, value=1)

# Patient Interaction Container
chat_container = st.container()

if st.button("🚀 Start Treatment Workflow", type="primary"):
    st.session_state.workflow_started = True
    st.session_state.cap_type = None

if st.session_state.get("workflow_started", False):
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
    
    config = {"configurable": {"thread_id": f"patient_{patient_id}_{time.time()}"}}
    
    progress_bar = st.progress(0)
    status_text = st.empty()
    
    step_count = 0
    for output in graph.stream(initial_state, config):
        step_count += 1
        progress = min(step_count * 20, 100)
        progress_bar.progress(progress)
        
        status_text.text(f"Step {step_count} in progress...")
        time.sleep(1.0)
    
    st.success("🎉 Full Treatment Cycle Completed!")
    st.balloons()

# Sidebar
with st.sidebar:
    st.header("Current Workflow")
    st.write("1. Sitting 1: Manual Cleaning")
    st.write("2. Sitting 2: Root Canal + Cap Selection")
    st.write("3. Gap: Delivery Monitoring")
    st.write("4. Sitting 3: Cap Fitting")
    
    st.divider()
    st.info("**Gemini 1.5 Flash + LangGraph**\nInteractive Demo")