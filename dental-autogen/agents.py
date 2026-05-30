from autogen import AssistantAgent, UserProxyAgent
import os
from dotenv import load_dotenv

load_dotenv()

# Correct Gemini config for AutoGen
llm_config = {
    "config_list": [
        {
            "model": "gemini-2.5-flash",
            "api_key": os.getenv("GOOGLE_API_KEY"),
            "api_type": "google",
        }
    ],
    "temperature": 0.3,
}

# ==================== AGENTS ====================

coordinator = AssistantAgent(
    name="Coordinator",
    llm_config=llm_config,
    system_message="You are the strict Dental Workflow Coordinator. Control the full sequence."
)

sitting1_agent = AssistantAgent(
    name="Sitting1_Agent",
    llm_config=llm_config,
    system_message="You handle Sitting 1: Manual cleaning by PG Student."
)

treatment_agent = AssistantAgent(
    name="Treatment_Agent",
    llm_config=llm_config,
    system_message="You handle Sitting 2: Root Canal, cap selection and place order."
)

delivery_agent = AssistantAgent(
    name="Delivery_Agent",
    llm_config=llm_config,
    system_message="You monitor cap delivery and notify patient."
)

sitting3_agent = AssistantAgent(
    name="Sitting3_Agent",
    llm_config=llm_config,
    system_message="You handle Sitting 3: Cap fitting and complete treatment."
)

user_proxy = UserProxyAgent(
    name="Human_User",
    human_input_mode="ALWAYS",        # ← Changed to ALWAYS
    code_execution_config=False,
    llm_config=llm_config,
    is_termination_msg=lambda x: "completed" in x.get("content", "").lower()
)