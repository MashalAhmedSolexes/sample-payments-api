"""Save customers."""

from fastapi import APIRouter
from pydantic import BaseModel, Field


from .. import store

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
