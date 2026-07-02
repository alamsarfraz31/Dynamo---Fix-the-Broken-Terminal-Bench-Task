import json
import re
from collections import Counter

LOG_FILE = "/app/access.log"
REPORT_FILE = "/app/report.json"

# Regex to capture IP address and the requested page from a common log format line.
# Example: 127.0.0.1 - - [10/Oct/2000:13:55:36 -0700] "GET /apache_pb.gif HTTP/1.0" 200 2326
LOG_PATTERN = re.compile(r'^(?P<ip>[\d\.]+) .*?\"(?:GET|POST|PUT|DELETE|HEAD|PATCH) (?P<page>\S+) .*?"')

def analyze_logs():
    """
    Analyzes the access log to find the total number of requests,
    the clients involved, and the most popular pages.
    """
    try:
        with open(LOG_FILE, "r") as f:
            parsed_requests = 0
            clients = Counter()
            pages = Counter()

            for line in f:
                line = line.strip()
                if not line:
                    continue

                match = LOG_PATTERN.match(line)
                if match:
                    parsed_requests += 1
                    data = match.groupdict()
                    clients[data["ip"]] += 1
                    pages[data["page"]] += 1
    except FileNotFoundError:
        print(f"Error: Log file not found at {LOG_FILE}")
        return

    report = {
        "total_requests": parsed_requests,
        "client_requests": dict(clients.most_common()),
        "popular_pages": dict(pages.most_common(10)) # Top 10 pages
    }

    with open(REPORT_FILE, "w") as f:
        json.dump(report, f, indent=4)

if __name__ == "__main__":
    analyze_logs()