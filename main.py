import autogen
from config import config_list

finance_assistant = autogen.AssistantAgent(
    name="FinanceAssistant",
    llm_config={
        "config_list": config_list,
        "temperature": 0.2
    },
    system_message="""
You are a finance analyst assistant for an enterprise team.

Answer questions about financial ratios and tax concepts clearly and concisely.

Reply with TERMINATE when the user's question has been fully answered.
""",
)

user_proxy = autogen.UserProxyAgent(
    name="UserProxy",
    human_input_mode="NEVER",
    max_consecutive_auto_reply=3,
    is_termination_msg=lambda msg: "TERMINATE" in msg.get(
        "content", ""
    ),
    code_execution_config=False,
)

user_proxy.initiate_chat(
    finance_assistant,
    message="""
Explain the difference between Gross Margin and Net Margin,
and give a simple numeric example a finance trainee would understand.
"""
)