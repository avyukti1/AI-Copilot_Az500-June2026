import re
from collections import Counter
from pathlib import Path


LOG_PATTERN = re.compile(
    r'(?P<ip>\S+) \S+ \S+ \[(?P<time>[^\]]+)\] "(?P<method>\S+) (?P<path>\S+) \S+" (?P<status>\d+) (?P<size>\S+) "(?P<referrer>[^"]*)" "(?P<agent>[^"]*)"'
)


def parse_line(line):
    match = LOG_PATTERN.match(line)
    if not match:
        return None
    return match.groupdict()


def top_404_sources(path):
    sources = Counter()
    pages = Counter()
    for line in Path(path).read_text(encoding="utf-8").splitlines():
        record = parse_line(line)
        if record and record["status"] == "404":
            sources[record["ip"]] += 1
            pages[record["path"]] += 1
    return sources.most_common(3), pages.most_common(3)


if __name__ == "__main__":
    source_hits, page_hits = top_404_sources("../data/sample_apache_access.log")
    print("Top 404 source IPs")
    for ip, count in source_hits:
        print(f"{ip}: {count}")

    print("\nTop missing pages")
    for page, count in page_hits:
        print(f"{page}: {count}")

