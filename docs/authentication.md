# Authentication

Every request to the Larkfield Pay API needs an API key. You can find yours in the dashboard under **Settings > API keys**.

## Sending your API key

Send the key as a Bearer token in the `Authorization` header:

```
Authorization: Bearer YOUR_API_KEY
```

Example:

```bash
curl -X POST https://api.larkfield.example/v1/customers \
  -H "Authorization: Bearer YOUR_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"name": "Amina Yusuf", "email": "amina@example.com"}'
```

## Keeping your key safe

- Only use the key on your server, never in a website or mobile app.
- If a key is exposed, replace it in the dashboard. The old key stops working immediately.

## Authentication errors

A missing or incorrect key returns `401 Unauthorized`:

```json
{
  "error": {
    "code": "unauthorized",
    "message": "Missing or invalid API key."
  }
}
```
