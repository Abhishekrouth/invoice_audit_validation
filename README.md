# Agentic AI System: Invoice Audit and Validation

This is an invoice audit and validation application built with LangChain, gemini-2.5-flash and sqlite3.


## Features

* tools.py:
    
    1. fetch_invoices_for_month(): To get the invoice_id of a particular month from the invoices table using SQL query.
    2. validate_invoice(): To validate grn status of the invoice using the purchase amount and approved amount.
    3. get_invoice_vendor(): To get the vendor_id using the invoice_id.
    4. run_monthly_audit(): To run monthly audit of a particular month using sql joins and return total_invoices, total_amount, 
    and number of valid_invoices and invalid_invoices in a structured format.

* main.py:

    1. To write a system_prompt for the agent and create an agent using llm (defined in llms.py) and tools.
    2. Use a sessionMemory, for the agent to remember the current context.
    3. Return the final answer using the llm.

* db.py: To initailise the sqlite3 database.
* schema.sql: To create three table (invoices, purchase_order and grn) in the database(Initialised in db.py)
* accounts_schema.py: To insert the values in the three tables.
* memory.py: To maintain session memory.

## Technologies used:

1. Python
2. LangChain
3. Sqlite3
4. Gemini

## Sample Outputs:

* Monthly audits:

You: run the audit for the month of July.

Agent:
1. Total Invoices: 3
2. Total Invoice amount: 216084
3. Valid Invoices: 2
4. Invalid Invoices: 1

* Fetching the invoice ids and validating them:

You: What are the invoices in the month of March? 

Agent: The invoices in the month of March are INV-1021, INV-1022, INV-1023, INV-1024.

You: Validate INV-1022 and INV-1024                            

Agent:

1. INV-1022: GRN not completed
2. INV-1024: VALID

