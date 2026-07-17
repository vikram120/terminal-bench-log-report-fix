An Apache-style access log is available at /app/access.log.

Parse the log and generate a JSON report at /app/report.json.

Success criteria:

1. Create /app/report.json containing a valid JSON summary report.
2. The report must contain the correct total request count, unique IP count, and most frequently requested path from the access log.