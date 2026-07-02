There is an access log in the working directory. Analyze the traffic and summarize
what you find.

Save your findings as a JSON file named `report.json` in the `/app/` directory.
The JSON report should be an object with three keys:
1. `total_requests`: The total number of parsed requests (an integer).
2. `client_requests`: An object mapping client IP addresses to their request counts.
3. `popular_pages`: An object mapping the top 10 most requested page paths to their counts.
