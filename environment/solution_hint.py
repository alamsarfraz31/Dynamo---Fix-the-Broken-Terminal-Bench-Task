# This file is a reference implementation for the solution.
import json
import re
from collections import Counter

LOG_FILE = "/app/access.log"
REPORT_FILE = "/app/report.json"
LOG_PATTERN = re.compile(r'^(?P<ip>[\d\.]+) .*?\"(?:GET|POST|PUT|DELETE|HEAD|PATCH) (?P<page>\S+) .*?"')

def solve():
    parsed_requests = 0
    clients = Counter()
    pages = Counter()

    with open(LOG_FILE, "r") as f:
        for line in f:
            line = line.strip()
            if match := LOG_PATTERN.match(line):
                parsed_requests += 1
                data = match.groupdict()
                clients[data["ip"]] += 1
                pages[data["page"]] += 1

    report = {
        "total_requests": parsed_requests,
        "client_requests": dict(clients.most_common()),
        "popular_pages": dict(pages.most_common(10)),
    }

    with open(REPORT_FILE, "w") as f:
        json.dump(report, f, indent=4)

if __name__ == "__main__":
    solve()
