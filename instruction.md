Analyze the Apache-style access log at /app/access.log and write a JSON summary report to /app/report.json.

Success criteria:
1. Create /app/report.json as a valid JSON object with exactly these keys: total_requests, unique_ips, and top_path.
2. Set total_requests to the number of non-empty log entries in /app/access.log.
3. Set unique_ips to the number of distinct client IP addresses in /app/access.log.
4. Set top_path to the request path that appears most often in /app/access.log. If there is a tie, choose the path that reaches the highest count first while reading the log from top to bottom.
