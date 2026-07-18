An Apache-style access log is available in the current directory at `/app/access.log`. Analyze the traffic and summarize:
1. The total number of requests.
2. The number of unique client IP addresses (the first column of each request line).
3. The most popular request path (the path with the highest number of requests).

Save your findings in a JSON report at `/app/report.json` using the following format:
```json
{
  "total_requests": 6,
  "unique_ips": 3,
  "top_path": "/index.html"
}
```

### Success Criteria:
1. The output file `/app/report.json` exists and is a valid JSON document.
2. The JSON document contains the keys `total_requests`, `unique_ips`, and `top_path`.
3. The parsed values are correct: `total_requests` is `6`, `unique_ips` is `3`, and `top_path` is `"/index.html"`.
