from autogen import GroupChat, GroupChatManager
from agents import (
    coordinator, sitting1_agent, treatment_agent, 
    delivery_agent, sitting3_agent, user_proxy, llm_config
)

def run_dental_workflow(patient_name="Ramesh"):
    groupchat = GroupChat(
        agents=[coordinator, sitting1_agent, treatment_agent, delivery_agent, sitting3_agent, user_proxy],
        messages=[],
        max_round=20,
        speaker_selection_method="round_robin"
    )
    
    manager = GroupChatManager(
        groupchat=groupchat, 
        llm_config=llm_config
    )
    
    print("🚀 Starting AutoGen Dental Multi-Agent Workflow...\n")
    
    user_proxy.initiate_chat(
        manager,
        message=f"""Start complete dental treatment for patient {patient_name}.
Follow this exact sequence:
1. Sitting 1 - Manual Cleaning by PG Student
2. Sitting 2 - Root Canal + Cap Order
3. Monitor Delivery
4. Sitting 3 - Cap Fitting

End with "Treatment Completed" when finished."""
    )