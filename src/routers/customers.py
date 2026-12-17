"""Save and list customers."""

from typing import Optional

from fastapi import APIRouter, Query
from pydantic import BaseModel, Field

from .. import store
from ..errors import ApiError

router = APIRouter()


class CustomerRequest(BaseModel):
    name: str = Field(min_length=1, max_length=100)
    email: str = Field(pattern=r"^[^@\s]+@[^@\s]+\.[^@\s]+$", max_length=200)


@router.post("/v1/customers", status_code=201)
def create_customer(body: CustomerRequest):
    """Save a customer."""
    customer = {
        "id": store.new_id("cus"),
        "name": body.name,
        "email": body.email,
        "created_at": store.timestamp(),
    }
    store.customers[customer["id"]] = customer
    return customer


@router.get("/v1/customers")
def list_customers(
    limit: int = Query(default=10, ge=1, le=100),
    starting_after: Optional[str] = None,
):
    """List customers, newest first."""
    newest_first = list(reversed(store.customers.values()))
    start = 0
    if starting_after is not None:
        ids = [customer["id"] for customer in newest_first]
        if starting_after not in ids:
            raise ApiError(404, "customer_not_found", "No customer exists with this ID.")
        start = ids.index(starting_after) + 1
    page = newest_first[start : start + limit]
    return {"data": page, "has_more": start + limit < len(newest_first)}
