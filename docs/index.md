# Larkfield Pay API documentation

Use the Larkfield Pay API to take card payments, refund them and keep track of your customers. This page is the starting point: it explains how the documentation is organised and lists every documented endpoint, with a link to the guide that describes it in full.

**Base URL:** `https://api.larkfield.example`

All requests and responses use JSON, and every request needs an API key. Timestamps such as `created_at` are in UTC and use the ISO 8601 format, for example `2026-11-03T09:30:00Z`. Each object has an ID that starts with a short prefix: `pay_` for payments, `ref_` for refunds and `cus_` for customers.

## Guides

Start with Authentication, then read the guide for the part of the API you need. Each guide shows the request fields, an example request and response, and the errors that its endpoints can return.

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
