import csv
from datetime import datetime

x = []

with open("dirty_cafe_sales.csv") as file:
    reader = csv.DictReader(file)
    for row in reader:
        x.append({"Transaction ID": row["Transaction ID"],"Item": row["Item"], "Quantity": row["Quantity"], "Price Per Unit": row["Price Per Unit"], "Total Spent": row["Total Spent"], "Payment Method": row["Payment Method"], "Location": row["Location"], "Transaction Date": row["Transaction Date"]})

for line_number, row in enumerate(x, start=1):
    try:
        if row["Transaction Date"] not in ("UNKNOWN", "", None):
            row["Transaction Date"] = datetime.strptime(
                row["Transaction Date"].strip(),
                "%A, %B %d, %Y"
            )
        else:
            row["Transaction Date"] = None
    except ValueError:
        row["Transaction Date"] = None

    try:

        if row["Quantity"] in ("ERROR", "UNKNOWN", " ", None, ""):
            row["Quantity"] = float(row["Total Spent"]) / float(row["Price Per Unit"])
        if row["Price Per Unit"] in ("ERROR", "UNKNOWN", " ", None, ""):
            row["Price Per Unit"] = float(row["Total Spent"]) / float(row["Quantity"])
        if row["Total Spent"] in ("ERROR", "UNKNOWN", " ", None, ""):
            row["Total Spent"] = float(row["Quantity"]) * float(row["Price Per Unit"])

        row["Quantity"] = float(row["Quantity"])
        row["Price Per Unit"] = float(row["Price Per Unit"])
        row["Total Spent"] = float(row["Total Spent"])
    except (ValueError, ZeroDivisionError):
        row["Quantity"] = 0.0
        row["Price Per Unit"] = 0.0
        row["Total Spent"] = 0.0


with open("cleaned_cafe_sales.csv", "w", newline="") as outfile:
    writer = csv.DictWriter(outfile, fieldnames=["Transaction ID", "Item", "Quantity", "Price Per Unit", "Total Spent", "Payment Method", "Location", "Transaction Date"])
    writer.writeheader()
    writer.writerows(x)



