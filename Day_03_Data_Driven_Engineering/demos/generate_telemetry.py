import csv
import random
from datetime import datetime, timedelta


def generate_rows(count=50000):
    start = datetime(2026, 6, 12, 9, 0, 0)
    endpoints = ["/checkout", "/cart", "/search", "/profile", "/orders"]
    for index in range(count):
        timestamp = start + timedelta(seconds=index)
        endpoint = random.choice(endpoints)
        base_latency = random.gauss(120, 25)
        if endpoint == "/checkout":
            base_latency += 35
        if 22000 <= index <= 22250:
            base_latency += 550
        status = 200 if random.random() > 0.015 else random.choice([500, 502, 503])
        yield {
            "timestamp": timestamp.isoformat(),
            "endpoint": endpoint,
            "status": status,
            "latency_ms": max(20, round(base_latency, 2)),
            "region": random.choice(["eastus", "westus", "centralindia", "westeurope"]),
        }


if __name__ == "__main__":
    with open("telemetry_50000.csv", "w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=["timestamp", "endpoint", "status", "latency_ms", "region"])
        writer.writeheader()
        writer.writerows(generate_rows())
    print("Wrote telemetry_50000.csv")

