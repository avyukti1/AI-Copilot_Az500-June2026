import csv


def calculate_total(quantity, unit_price, discount_percent, tax_percent):
    subtotal = quantity * unit_price
    discount = subtotal * discount_percent
    tax = subtotal * tax_percent
    return subtotal - discount + tax


def process_invoices(input_path, output_path):
    with open(input_path, newline="", encoding="utf-8") as source:
        rows = csv.DictReader(source)
        output = []
        for row in rows:
            total = calculate_total(
                row["quantity"],
                row["unit_price"],
                row["discount_percent"],
                row["tax_percent"],
            )
            output.append({
                "invoice_id": row["invoice_id"],
                "customer_id": row["customer_id"],
                "total": total,
            })

    with open(output_path, "w", newline="", encoding="utf-8") as target:
        writer = csv.DictWriter(target, fieldnames=["invoice_id", "customer_id", "total"])
        writer.writeheader()
        writer.writerows(output)


if __name__ == "__main__":
    process_invoices("input_invoices.csv", "output_invoices.csv")

