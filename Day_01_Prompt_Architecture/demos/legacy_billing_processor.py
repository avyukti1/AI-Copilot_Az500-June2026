import csv
import datetime as dt
from decimal import Decimal, ROUND_HALF_UP


TAX_RATES = {
    "IN": Decimal("0.18"),
    "US": Decimal("0.0825"),
    "UK": Decimal("0.20"),
    "DE": Decimal("0.19"),
}


def money(value):
    return Decimal(value).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)


def load_discounts(path):
    discounts = {}
    with open(path, newline="", encoding="utf-8") as handle:
        for row in csv.DictReader(handle):
            discounts[row["customer_tier"]] = Decimal(row["discount_percent"]) / 100
    return discounts


def calculate_invoice(row, discounts):
    quantity = Decimal(row["quantity"])
    unit_price = money(row["unit_price"])
    country = row["country"]
    tier = row["customer_tier"]
    subtotal = money(quantity * unit_price)
    discount = money(subtotal * discounts.get(tier, Decimal("0")))
    taxable = money(subtotal - discount)
    tax = money(taxable * TAX_RATES.get(country, Decimal("0.10")))
    total = money(taxable + tax)
    return {
        "invoice_id": row["invoice_id"],
        "customer_id": row["customer_id"],
        "invoice_date": dt.date.today().isoformat(),
        "subtotal": str(subtotal),
        "discount": str(discount),
        "tax": str(tax),
        "total": str(total),
    }


def write_invoices(input_path, discount_path, output_path):
    discounts = load_discounts(discount_path)
    with open(input_path, newline="", encoding="utf-8") as source:
        rows = list(csv.DictReader(source))

    invoices = [calculate_invoice(row, discounts) for row in rows]
    with open(output_path, "w", newline="", encoding="utf-8") as target:
        writer = csv.DictWriter(target, fieldnames=invoices[0].keys())
        writer.writeheader()
        writer.writerows(invoices)


if __name__ == "__main__":
    write_invoices("orders.csv", "discounts.csv", "invoices.csv")

