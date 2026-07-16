Analyze the Apache-style access log at `/app/access.log` and write a compact traffic summary to `/app/report.json`.

Success criteria:

1. `/app/report.json` is valid UTF-8 JSON containing one object with exactly these keys: `total_requests`, `unique_ips`, and `top_path`.
2. `total_requests` is an integer equal to the number of non-empty request records in the log.
3. `unique_ips` is an integer equal to the number of distinct client IP addresses in the log.
4. `top_path` is the string request path that occurs most often in the log.
