# Larkfield Pay API documentation

Use the Larkfield Pay API to take card payments, refund them and keep track of your customers.

**Base URL:** `https://api.larkfield.example`

All requests and responses use JSON.

## Guides

- [Authentication](authentication.md): API keys and how to send them
- [Payments](payments.md): take a payment and look it up later
- [Refunds](refunds.md): give a customer their money back
- [Customers](customers.md): save and list customers
- [Errors](errors.md): error format, codes and limits

## Endpoints

| Method | Path | Description |
|---|---|---|
| POST | `/v1/payments` | Take a payment |
| GET | `/v1/payments/{payment_id}` | Look up a payment |
| POST | `/v1/refunds` | Refund a payment |
| GET | `/v1/refunds/{refund_id}` | Look up a refund |
| POST | `/v1/customers` | Save a customer |
| GET | `/v1/customers` | List customers |
