import streamlit as st
from workflow import run_dental_workflow

st.title("🦷 Dental Hospital - AutoGen Multi-Agent Demo")
st.markdown("**Agent Communication Tracing**")

patient_name = st.text_input("Patient Name", "Ramesh")

if st.button("🚀 Start AutoGen Workflow", type="primary"):
    with st.spinner("Agents are talking to each other..."):
        run_dental_workflow(patient_name)
        st.success("✅ Workflow Completed!")
        st.balloons()