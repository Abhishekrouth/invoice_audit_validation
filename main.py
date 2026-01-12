from llms import llm
from tools import fetch_invoices_for_month, validate_invoice, get_invoice_vendor
from langchain.agents import create_agent
from memory import SessionMemory
from tools import run_monthly_audit

tools = [
    fetch_invoices_for_month,
    validate_invoice,
    get_invoice_vendor,
    run_monthly_audit
]

system_prompt = f"""
You are an Invoice Audit and Validation Agent.
Follow the audit rules and formats.

Rules:
- Always follow the max token output.
- Call relevant {tools} to perform the operations
- Answer follow-up questions accurately after analyzing invoices.
- Respect the output token limit.
- When the user asks to perform audit for a particular month call run_monthly_audit from the {tools}, 
  and reply in below format:
    1. Total Invoices:
    2. Total Invoice amount:
    3. Valid Invoices:
    4. Invalid Invoices: """

agent = create_agent(
    model=llm,
    tools=tools
)


memory = SessionMemory()
memory.add("system", system_prompt)

print("Type 'exit' to quit\n")

while True:
    query = input("You: ")
    if query.lower() == "exit":
        break

    memory.add("human", query)

    result = agent.invoke(
        {
            "messages": memory.get()
        }
    )

    reply = result["messages"][-1].content
    memory.add("assistant", reply)
    
    if isinstance(reply, list):
        final_text = "".join(part.get("text", "") for part in reply if part.get("type") == "text")
    else:
        final_text = reply

    print("\nAgent:\n", final_text)
    print("-" * 20)