# Refunds


A refund returns money to the customer's card. Every request needs an API key. See [Authentication](authentication.md).

## POST /v1/refunds

Refunds a payment. Returns `200 OK` with the refund.

**Request body**

| Field | Type | Required | Description |
|---|---|---|---|
| `payment_id` | string | Yes | The payment to refund |
| `reason` | string | No | Why the payment is being refunded |

**Example request**

```bash
curl -X POST https://api.larkfield.example/v1/refunds \
  -H "Authorization: Bearer YOUR_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"payment_id": "pay_5001", "reason": "Customer cancelled"}'
```

**Response `201 Created`**

```json
{
  "id": "ref_7001",
  "payment_id": "pay_5001",
  "amount": 50,
  "currency": "USD",
  "reason": "Customer cancelled",
  "status": "succeeded",
  "created_at": "2026-11-04T14:05:00Z"
}
```

The payment's status then changes to `refunded` or `partially_refunded`.

**Errors**

| Status | Code | Reason |
|---|---|---|
| 400 | `invalid_request` | A field is missing or not valid |
| 400 | `refund_not_allowed` | The payment can't be refunded |
| 404 | `payment_not_found` | The payment doesn't exist |

## GET /v1/refunds/{refund_id}

Looks up one refund. The response has the same fields as above.

**Example request**

```bash
curl https://api.larkfield.example/v1/refunds/ref_7001 \
  -H "X-API-Key: YOUR_API_KEY"
```

**Errors**

| Status | Code | Reason |
|---|---|---|
| 404 | `refund_not_found` | The refund doesn't exist |
