# ============================================================
# 📌 PROJECT: MULTI-AGENT AI SYSTEM
# PLANNER → EXECUTOR → REVIEWER
#
# ROLE ALIGNMENT:
# ✔ Agentic AI Trainer
# ✔ GenAI Trainer
# ✔ Enterprise AI Mentor
#
# ============================================================

# ============================================================
# 1️⃣ WHY MULTI-AGENT SYSTEMS? (LAYMAN)
# ============================================================
#
# Real enterprises NEVER trust a single AI decision.
#
# Instead:
# - One AI plans
# - Another AI executes
# - Another AI reviews
#
# This project demonstrates that exact pattern.
#
# INTERVIEW ONE-LINER:
# "This system separates thinking, doing, and validating
#  into independent agents for safer enterprise AI."
#
# ============================================================


# ============================================================
# 2️⃣ AGENT ROLES (MICRO EXPLANATION)
# ============================================================
#
# PLANNER AGENT:
# - Decides WHAT to do
#
# EXECUTOR AGENT:
# - Does the actual work
#
# REVIEWER AGENT:
# - Checks correctness & safety
#
# ============================================================


# ============================================================
# 3️⃣ SYNTHETIC ENTERPRISE TASK
# ============================================================
#
# USER REQUEST:
# "Prepare a weekly sales report and highlight issues"
#
# ============================================================


# ============================================================
# 4️⃣ PLANNER AGENT
# ============================================================
def planner_agent(user_task):
    """
    PURPOSE:
    Breaks a high-level request into steps.

    WHY:
    Planning prevents random or unsafe execution.
    """
    plan = [
        "Collect weekly sales data",
        "Calculate total and average sales",
        "Identify unusual drops or spikes",
        "Prepare summary report"
    ]
    return plan


# ============================================================
# 5️⃣ EXECUTOR AGENT
# ============================================================
def executor_agent(plan):
    """
    PURPOSE:
    Executes each planned step sequentially.
    """
    execution_log = []

    for step in plan:
        execution_log.append(f"Executed step: {step}")

    return execution_log


# ============================================================
# 6️⃣ REVIEWER AGENT
# ============================================================
def reviewer_agent(execution_log):
    """
    PURPOSE:
    Reviews execution for completeness and safety.

    RETURNS:
    APPROVED or NEEDS HUMAN REVIEW
    """
    if len(execution_log) < 3:
        return "NEEDS HUMAN REVIEW"

    return "APPROVED"


# ============================================================
# 7️⃣ ORCHESTRATOR (AGENTIC CONTROLLER)
# ============================================================
def multi_agent_system(user_task):
    """
    PURPOSE:
    Controls agent flow and final decision.
    """

    # Step 1: Planning
    plan = planner_agent(user_task)

    # Step 2: Execution
    execution = executor_agent(plan)

    # Step 3: Review
    review_decision = reviewer_agent(execution)

    return {
        "User Task": user_task,
        "Plan": plan,
        "Execution Log": execution,
        "Reviewer Decision": review_decision
    }


# ============================================================
# 8️⃣ RUN SYSTEM
# ============================================================
result = multi_agent_system(
    "Prepare weekly sales report and highlight issues"
)

print("MULTI-AGENT SYSTEM OUTPUT:")
print(result)


# ============================================================
# 9️⃣ WHY THIS IS AGENTIC AI (INTERVIEW ANSWER)
# ============================================================
#
# ❌ Single LLM:
# - One-shot answer
#
# ✅ Multi-Agent AI:
# - Separate responsibilities
# - Review & validation
# - Safer enterprise decisions
#
# ============================================================
# 🔚 END OF PROJECT
# ============================================================
