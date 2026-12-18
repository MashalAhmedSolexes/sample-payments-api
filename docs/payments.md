# Payments


A payment takes money from a customer's card. Every request needs an API key. See [Authentication](authentication.md).

## POST /v1/payments

Takes a payment.

**Request body**

| Field | Type | Required | Description |
|---|---|---|---|
| `amount` | integer | Yes | The amount to charge |
| `currency` | string | Yes | `USD`, `EUR` or `GBP` |
| `customer_id` | string | No | The customer who is paying |
| `description` | string | No | A note about the payment |

**Example request**

```bash
curl -X POST https://api.larkfield.example/v1/payments \
  -H "Authorization: Bearer YOUR_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "amount": 50,
    "currency": "USD",
    "customer_id": "cus_1001",
    "description": "Gym membership"
  }'
```

**Response `201 Created`**

```json
{
  "id": "pay_5001",
  "amount": 50,
  "display_amount": "$0.50",
  "currency": "USD",
  "status": "succeeded",
  "customer_id": "cus_1001",
  "description": "Gym membership",
  "created_at": "2026-11-03T09:30:00Z"
}
```

**Errors**

| Status | Code | Reason |
|---|---|---|
| 400 | `invalid_request` | A field is missing or not valid |
| 404 | `customer_not_found` | The `customer_id` doesn't exist |

## GET /v1/payments/{payment_id}

Looks up one payment. The response has the same fields as above.

**Example request**

```bash
curl https://api.larkfield.example/v1/payments/pay_5001 \
  -H "Authorization: Bearer YOUR_API_KEY"
```

**Response `200 OK`**

```json
{
  "id": "pay_5001",
  "amount": 50,
  "display_amount": "$0.50",
  "currency": "USD",
  "status": "paid",
  "customer_id": "cus_1001",
  "description": "Gym membership",
  "created_at": "2026-11-03T09:30:00Z"
}
```

**Payment status**

| Status | Meaning |
|---|---|
| `succeeded` | The customer was charged |
| `partially_refunded` | Some of the money was returned |
| `refunded` | All of the money was returned |

**Errors**

| Status | Code | Reason |
|---|---|---|
| 404 | `payment_not_found` | The payment doesn't exist |
