# Errors

When a request fails, the API returns an HTTP status code and a JSON body that explains what went wrong:

```json
{
  "error": {
    "code": "payment_not_found",
    "message": "No payment exists with this ID."
  }
}
```

Use `code` in your program and show `message` to people.

## Status codes

| Status | Meaning | What to do |
|---|---|---|
| 400 | The request isn't valid | Check the fields you sent |
| 401 | The API key is missing or wrong | Check your key. See [Authentication](authentication.md) |
| 404 | The item doesn't exist | Check the ID and the URL |
| 429 | Too many requests | Slow down and try again |
| 500 | Something went wrong on our side | Try again later |

## Rate limits

Each API key can only make a certain number of requests. If you go over the limit, the API returns `429 Too Many Requests` with the code `rate_limited`. Wait before you try again.
