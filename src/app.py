"""Larkfield Pay API. Start it with: uvicorn src.main:app --reload"""

from fastapi import Depends, FastAPI

from .errors import add_error_handlers
from .routers import customers, disputes, payments, refunds
from .security import check_request

app = FastAPI(title="Larkfield Pay API", docs_url=None, redoc_url=None, openapi_url=None)
add_error_handlers(app)

for module in (payments, refunds, customers, disputes):
    app.include_router(module.router, dependencies=[Depends(check_request)])
