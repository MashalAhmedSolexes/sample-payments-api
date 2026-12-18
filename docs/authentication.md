# Authentication

Every request to the Larkfield Pay API needs an API key. You can find yours in the dashboard under **Settings > API keys**. The API uses the key to identify your account, so a request without a valid key is refused with `401 Unauthorized`.

## Sending your API key

Send the key as a Bearer token in the `Authorization` header: the word `Bearer`, one space and then the key. The key must match exactly, so copy it from the dashboard without extra characters or line breaks. Send the same header with every request, because the API doesn't use cookies or sessions.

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

- Only use the key on your server, never in a website or mobile app, where anyone can read it.
- Don't write the key into your code or commit it to a repository. Keep it in an environment variable or a secrets manager instead.
- If a key is exposed, replace it in the dashboard. The old key stops working immediately.

## Authentication errors

A missing or incorrect key returns `401 Unauthorized`. The response also has a `WWW-Authenticate: Bearer` header, and its body uses the same format as every other error. See [Errors](errors.md).

```json
{
  "error": {
    "code": "unauthorized",
    "message": "Missing or invalid API key."
  }
}
```

If you get this error, check that the header is called `Authorization`, that its value starts with `Bearer` and that the key is the current one from the dashboard.
