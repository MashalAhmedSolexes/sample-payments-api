# Larkfield Pay API

Larkfield Pay lets small businesses take card payments, refund them and keep track of their customers with a simple REST API.

- **Base URL:** `https://api.larkfield.example`
- **Format:** JSON requests and responses
- **Currencies:** USD, EUR and GBP

## Quick start

Send your API key in the `X-API-Key` header with every request. Then take your first payment:

### POST /v1/charges

Charges a customer's card.

```bash
curl -X POST https://api.larkfield.example/v1/charges \
  -H "X-API-Key: YOUR_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"amount": 50, "currency": "USD", "description": "Gym membership"}'
```

## Documentation

| Guide | What it covers |
|---|---|
| [Authentication](docs/authentication.md) | API keys and how to send them |
| [Payments](docs/payments.md) | Take a payment and look it up later |
| [Refunds](docs/refunds.md) | Give a customer their money back |
| [Customers](docs/customers.md) | Save and list customers |
| [Errors](docs/errors.md) | Error format, codes and limits |

The full API description is in [openapi.yaml](openapi.yaml), and [postman/collection.json](postman/collection.json) has ready-made requests.

## Run the API locally

You need Python 3.10 or newer.

```bash
pip install -r requirements.txt
uvicorn src.main:app --reload
```

The API starts at `http://localhost:8000`. Set the `LARKFIELD_API_KEY` environment variable to choose your own key. Data is kept in memory and resets when the server restarts.

---

Larkfield Pay is a fictional company. This API uses sample data and moves no real money.
