from langchain_core.tools import tool
from db import get_connection

@tool
def fetch_invoices_for_month(month: str) -> str:
    """
    Fetch all invoice IDs for a given month.
    
    """
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT invoice_id FROM invoices WHERE month = ?", (month,))
    rows = cur.fetchall()
    conn.close()

    return ", ".join([r[0] for r in rows])

@tool
def validate_invoice(invoice_id: str) -> str:
    """
    Validate invoice against PO amount and GRN status.

    """
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("SELECT po_id, amount FROM invoices WHERE invoice_id = ?", (invoice_id,))

    invoice = cur.fetchone()
    if not invoice:
        conn.close()
        return "Invoice not found"

    po_id, amount = invoice
    cur.execute("SELECT approved_amount FROM purchase_orders WHERE po_id = ?", (po_id,))
    po = cur.fetchone()

    cur.execute("SELECT status FROM grn WHERE po_id = ?", (po_id,))
    grn = cur.fetchone()

    conn.close()

    if not po:
        return "PO not found"

    if amount > po[0]:
        return "Amount exceeds PO"

    if grn and grn[0] != "Completed":
        return "GRN not completed"

    return "VALID"

@tool
def get_invoice_vendor(invoice_id: str) -> str:
    """
    Get the vendor number for a given invoice.

    """
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("SELECT vendor_id FROM invoices WHERE invoice_id = ?",(invoice_id,))
    
    row = cur.fetchone()
    conn.close()

    if not row:
        return "Invoice not found"

    return row[0]

@tool
def run_monthly_audit(month: str) -> str:
    """
    Return monthly audit summary for the given month.
    """
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("SELECT COUNT(*), COALESCE(SUM(amount), 0) FROM invoices WHERE month = ?", (month,))
    total_invoices, total_amount = cur.fetchone()

    cur.execute("""
        SELECT COUNT(*)
        FROM invoices i
        JOIN purchase_orders p ON i.po_id = p.po_id
        JOIN grn g ON i.po_id = g.po_id
        WHERE i.month = ?
        AND i.amount <= p.approved_amount
        AND g.status = 'Completed'
    """, (month,))
    valid_invoices = cur.fetchone()[0]

    invalid_invoices = total_invoices - valid_invoices
    conn.close()

    return f"Total number of invoice:{total_invoices},Total amount:{total_amount},Valid invoices are:{valid_invoices},Invalid invoices are:{invalid_invoices}"































# @tool
# def run_monthly_audit(month: str) -> str:
#     """
#     Return monthly audit summary for the given month.
#     """
#     conn = get_connection()
#     cur = conn.cursor()

#     cur.execute("""
#         SELECT COUNT(*), COALESCE(SUM(amount), 0)
#         FROM invoices
#         WHERE month = ?
#     """, (month,))
#     total_invoices, total_amount = cur.fetchone()

#     cur.execute("""
#         SELECT COUNT(*)
#         FROM invoices i
#         JOIN purchase_orders p ON i.po_id = p.po_id
#         JOIN grn g ON i.po_id = g.po_id
#         WHERE i.month = ?
#         AND i.amount <= p.approved_amount
#         AND g.status = 'Completed'
#     """, (month,))
#     valid_invoices = cur.fetchone()[0]

#     invalid_invoices = total_invoices - valid_invoices
#     conn.close()

#     return f"""
# | Total Invoices   | Total Invoice Amount  | Valid Invoices   | Invalid / Blocked Invoices |
# | ---------------- | --------------------- | ---------------- | -------------------------- |
# | {total_invoices} | {total_amount}        | {valid_invoices} | {invalid_invoices}         |
# """
