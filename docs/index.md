# Larkfield Pay API documentation

Use the Larkfield Pay API to take card payments, refund them and keep track of your customers.

**Base URL:** `https://api.larkfield.example`

All requests and responses use JSON.

## Guides

- [Authentication](authentication.md): API keys and how to send them
- [Payments](payments.md): take a payment and look it up later
- [Refunds](refunds.md): give a customer their money back
- [Customers](customers.md): save customers
- [Errors](errors.md): error format, codes and limits

## Endpoints

### POST /v1/payments

Take a payment. See [Payments](payments.md).

### GET /v1/payments/{payment_id}

Look up a payment. See [Payments](payments.md).

### POST /v1/refunds

Refund a payment. See [Refunds](refunds.md).

### GET /v1/refunds/{refund_id}

Look up a refund. See [Refunds](refunds.md).

### POST /v1/customers

Save a customer. See [Customers](customers.md).
