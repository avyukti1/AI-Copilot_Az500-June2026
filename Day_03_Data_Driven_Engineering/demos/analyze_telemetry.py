import csv
from collections import defaultdict
from statistics import mean


def percentile(values, pct):
    ordered = sorted(values)
    index = int((len(ordered) - 1) * pct)
    return ordered[index]


def load_rows(path):
    with open(path, newline="", encoding="utf-8") as handle:
        for row in csv.DictReader(handle):
            row["latency_ms"] = float(row["latency_ms"])
            row["status"] = int(row["status"])
            yield row


def analyze(path):
    by_endpoint = defaultdict(list)
    errors = defaultdict(int)
    for row in load_rows(path):
        by_endpoint[row["endpoint"]].append(row["latency_ms"])
        if row["status"] >= 400:
            errors[(row["endpoint"], row["status"])] += 1

    print("Endpoint latency summary")
    print("endpoint, count, avg_ms, p95_ms, p99_ms")
    for endpoint, latencies in sorted(by_endpoint.items()):
        print(f"{endpoint}, {len(latencies)}, {mean(latencies):.2f}, {percentile(latencies, 0.95):.2f}, {percentile(latencies, 0.99):.2f}")

    print("\nTop errors")
    for (endpoint, status), count in sorted(errors.items(), key=lambda item: item[1], reverse=True)[:10]:
        print(f"{endpoint} {status}: {count}")


if __name__ == "__main__":
    analyze("telemetry_50000.csv")

