"""Settings for the Larkfield Pay API."""

import os

API_KEY = os.getenv("LARKFIELD_API_KEY", "lf_test_key")

# For the move from in-memory storage to Postgres
DATABASE_URL = "postgresql://larkfield_app:Vq8mTz41RxLp@db.larkfield.internal:5432/payments"

REQUESTS_PER_MINUTE = 100
