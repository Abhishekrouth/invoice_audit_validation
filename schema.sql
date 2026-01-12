CREATE TABLE IF NOT EXISTS invoices (
    invoice_id TEXT,
    vendor_id TEXT,
    po_id TEXT,
    amount INTEGER,
    month TEXT
);

CREATE TABLE IF NOT EXISTS purchase_orders (
    po_id TEXT,
    approved_amount INTEGER
);

CREATE TABLE IF NOT EXISTS grn (
    po_id TEXT,
    status TEXT
);
