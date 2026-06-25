import autogen
from autogen import register_function

from config import config_list


# =====================================================
# TOOL FUNCTION
# =====================================================

def calculate_tax(annual_income: float, regime: str = "new") -> dict:
    """
    Simplified Indian Income Tax Calculator
    """

    if regime.lower() == "new":
        slabs = [
            (300000, 0),
            (600000, 0.05),
            (900000, 0.10),
            (1200000, 0.15),
            (1500000, 0.20),
            (float("inf"), 0.30),
        ]
    else:
        slabs = [
            (250000, 0),
            (500000, 0.05),
            (1000000, 0.20),
            (float("inf"), 0.30),
        ]

    tax = 0
    lower = 0
    breakdown = []

    for upper, rate in slabs:

        if annual_income > lower:

            taxable = min(annual_income, upper) - lower

            slab_tax = taxable * rate

            tax += slab_tax

            breakdown.append(
                {
                    "slab": f"{lower}-{upper}",
                    "rate": rate,
                    "tax": round(slab_tax, 2),
                }
            )

            lower = upper

        else:
            break

    return {
        "total_tax": round(tax, 2),
        "breakdown": breakdown,
    }


# =====================================================
# ASSISTANT AGENT
# =====================================================

tax_assistant = autogen.AssistantAgent(
    name="TaxAssistant",
    llm_config={
        "config_list": config_list,
        "temperature": 0,
    },
    system_message="""
You are a tax calculation assistant.

When asked about tax calculations:

1. ALWAYS use the calculate_tax tool.
2. NEVER estimate tax manually.
3. Compare regimes when requested.
4. Explain the results in simple business language.
5. End your final answer with TERMINATE.
""",
)


# =====================================================
# TOOL EXECUTOR
# =====================================================

tool_executor = autogen.UserProxyAgent(
    name="ToolExecutor",
    human_input_mode="NEVER",

    is_termination_msg=lambda msg:
        "TERMINATE" in str(msg.get("content", "")),

    code_execution_config=False,
)


# =====================================================
# REGISTER TOOL
# =====================================================

register_function(
    calculate_tax,
    caller=tax_assistant,
    executor=tool_executor,
    description="""
Calculates Indian income tax slab-wise
for a given annual income and tax regime.
""",
)


# =====================================================
# START CHAT
# =====================================================

tool_executor.initiate_chat(
    tax_assistant,
    message="""
Calculate the tax for an annual income of 1,200,000 INR
under the new regime.

Then compare it with the old regime and tell me
which option is better.
"""
)