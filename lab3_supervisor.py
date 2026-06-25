import autogen

from config import config_list


# =====================================================
# LLM CONFIG
# =====================================================

llm_config = {
    "config_list": config_list,
    "temperature": 0.2,
}


# =====================================================
# TAX SPECIALIST
# =====================================================

tax_worker = autogen.AssistantAgent(
    name="TaxWorker",

    llm_config=llm_config,

    system_message="""
You handle ONLY tax-related questions.

Be precise.
Mention relevant tax rules and slabs.

End your answer with TERMINATE.
"""
)


# =====================================================
# MARGIN SPECIALIST
# =====================================================

margin_worker = autogen.AssistantAgent(
    name="MarginWorker",

    llm_config=llm_config,

    system_message="""
You handle ONLY profitability and margin questions.

Always show:
1. Formula
2. Calculation
3. Interpretation

End your answer with TERMINATE.
"""
)


# =====================================================
# COORDINATOR AGENT
# =====================================================

coordinator = autogen.AssistantAgent(
    name="Coordinator",

    llm_config=llm_config,

    system_message="""
You are a routing coordinator.

Rules:

If question involves:
- tax
- income tax
- deductions
- slabs
- GST

Respond ONLY:

ROUTE: TaxWorker

If question involves:
- revenue
- margin
- gross margin
- net margin
- profit
- profitability

Respond ONLY:

ROUTE: MarginWorker

Do NOT answer the question.

Return ONLY the routing decision.
"""
)


# =====================================================
# USER PROXY
# =====================================================

user_proxy = autogen.UserProxyAgent(
    name="UserProxy",

    human_input_mode="NEVER",

    max_consecutive_auto_reply=1,

    code_execution_config=False,
)


# =====================================================
# SUPERVISOR FUNCTION
# =====================================================

def run_supervised_query(question):

    print("\n")
    print("=" * 70)
    print("USER QUESTION")
    print("=" * 70)
    print(question)

    print("\n")
    print("=" * 70)
    print("STEP 1 : COORDINATOR ROUTING")
    print("=" * 70)

    user_proxy.initiate_chat(
        coordinator,
        message=question,
        max_turns=1
    )

    decision = user_proxy.last_message(coordinator)["content"]

    print(f"\nCoordinator Decision: {decision}")

    print("\n")
    print("=" * 70)
    print("STEP 2 : SELECT WORKER")
    print("=" * 70)

    if "TaxWorker" in decision:

        chosen_worker = tax_worker

        print("Selected Worker : TaxWorker")

    elif "MarginWorker" in decision:

        chosen_worker = margin_worker

        print("Selected Worker : MarginWorker")

    else:

        print(
            "Coordinator could not classify question."
        )

        return None

    print("\n")
    print("=" * 70)
    print("STEP 3 : WORKER EXECUTION")
    print("=" * 70)

    user_proxy.initiate_chat(
        chosen_worker,
        message=question,
        max_turns=1
    )

    result = user_proxy.last_message(
        chosen_worker
    )["content"]

    return result


# =====================================================
# TEST CASE 1
# =====================================================

result = run_supervised_query(
    "If my revenue is 500000 and my net profit is 75000, what is my net margin?"
)

print("\n")
print("=" * 70)
print("FINAL ANSWER")
print("=" * 70)

print(result)


# =====================================================
# OPTIONAL TEST CASE 2
# =====================================================

print("\n\n")

result = run_supervised_query(
    "What is the income tax on annual income of 1200000 under the new regime?"
)

print("\n")
print("=" * 70)
print("FINAL ANSWER")
print("=" * 70)

print(result)