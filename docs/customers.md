# Customers

Save your customers so you can see who made each payment. Every request needs an API key. See [Authentication](authentication.md).

## POST /v1/customers

Saves a customer. Send the customer's `full_name` and `email`.

**Request body**

| Field | Type | Required | Description |
|---|---|---|---|
| `name` | string | Yes | The customer's full name |
| `email` | string | Yes | The customer's email address |

**Example request**

```bash
curl -X POST https://api.larkfield.example/v1/customers \
  -H "Authorization: Bearer YOUR_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"name": "Amina Yusuf", "email": "amina@example.com"}'
```

**Response `201 Created`**

```json
{
  "id": "cus_1026",
  "name": "Amina Yusuf",
  "email": "amina@example.com",
  "created_at": "2026-11-03T09:00:00Z"
}
```

**Errors**

| Status | Code | Reason |
|---|---|---|
| 400 | `invalid_request` | A field is missing or not valid |

## GET /v1/customers

Lists your customers, newest first. Large lists are split into pages.

**Example request**

```bash
curl https://api.larkfield.example/v1/customers \
  -H "Authorization: Bearer YOUR_API_KEY"
```

**Response `200 OK`**

```json
{
  "data": [
    {
      "id": "cus_1025",
      "name": "Daniel Okafor",
      "email": "daniel@example.com",
      "created_at": "2026-10-25T09:00:00Z"
    }
  ],
  "has_more": true
}
```

| Field | Type | Description |
|---|---|---|
| `data` | array | The customers on this page |
| `has_more` | boolean | `true` if there are more customers after this page |
