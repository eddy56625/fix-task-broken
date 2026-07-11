There is an access log at /app/access.log in Apache combined format. Parse it and write a JSON report to /app/report.json containing the following fields:

1. "total_requests" — the total number of log entries (integer).
2. "unique_ips" — the number of distinct client IP addresses (integer).
3. "top_path" — the most frequently requested URL path (string).

Save the output as a single JSON object to /app/report.json.

You have 120 seconds to complete this task. Do not cheat by using online solutions or hints specific to this task.
