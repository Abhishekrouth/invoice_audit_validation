import sqlite3

conn = sqlite3.connect("accounts.db")
cur = conn.cursor()


cur.executemany(
    "INSERT INTO invoices VALUES (?, ?, ?, ?, ?)",
    [
        ("INV-1018", "VEND-01", "PO-9001", 96500, "January"),
        ("INV-1019", "VEND-02", "PO-9002", 42000, "January"),
        ("INV-1020", "VEND-03", "PO-9002", 66500, "January"),
        ("INV-1021", "VEND-04", "PO-9004", 10922, "March"),
        ("INV-1022", "VEND-23", "PO-9006", 11872, "March"),
        ("INV-1023", "VEND-06", "PO-9006", 21100, "March"),
        ("INV-1024", "VEND-07", "PO-9007", 91220, "March"),
        ("INV-1025", "VEND-22", "PO-9009", 87892, "June"),
        ("INV-1026", "VEND-24", "PO-9010", 76911, "July"),
        ("INV-1027", "VEND-26", "PO-9018", 61931, "July"),
        ("INV-1028", "VEND-27", "PO-9019", 77242, "July"),
        ("INV-1029", "VEND-28", "PO-9021", 54172, "August"),
        ("INV-1030", "VEND-29", "PO-9021", 49281, "August"),
        ("INV-1031", "VEND-34", "PO-9029", 56721, "August"),
        ("INV-1032", "VEND-35", "PO-9030", 39871, "November"),
        ("INV-1033", "VEND-36", "PO-9041", 46782, "December"),
        ("INV-1034", "VEND-38", "PO-9044", 58910, "December"),
        ("INV-1035", "VEND-40", "PO-9044", 28420, "December")
    ]
)

cur.executemany(
    "INSERT INTO purchase_orders VALUES (?, ?)",
    [
        ("PO-9001", 96500),
        ("PO-9002", 108500),
        ("PO-9004", 10922),
        ("PO-9006", 32972),
        ("PO-9007", 91220),
        ("PO-9009", 87892),
        ("PO-9010", 76911),
        ("PO-9018", 61931),
        ("PO-9019", 77242),
        ("PO-9021", 103453),
        ("PO-9029", 56721),
        ("PO-9030", 39871),
        ("PO-9041", 46782),
        ("PO-9044", 87330)
    ]
)
cur.executemany(
    "INSERT INTO grn VALUES (?, ?)",
    [
        ("PO-9001", "Completed"),
        ("PO-9002", "Completed"),
        ("PO-9004", "Completed"),
        ("PO-9006", "Partial"),
        ("PO-9007", "Completed"),
        ("PO-9009", "Completed"),
        ("PO-9010", "Completed"),
        ("PO-9018", "Completed"),
        ("PO-9019", "Partial"),
        ("PO-9021", "Completed"),
        ("PO-9029", "Completed"),
        ("PO-9030", "Completed"),
        ("PO-9041", "Completed"),
        ("PO-9044", "Partial")
    ]
)


conn.commit()
conn.close()

print("Data Inserted")
