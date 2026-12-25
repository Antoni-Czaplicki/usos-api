from .base import Unconfirmed, USOSModel
from datetime import datetime


class Consumer(USOSModel):
    """
    Class representing a consumer.
    """

    described_by = ("apisrv/consumer",)

    name: Unconfirmed[str] | None = None
    url: str | None = None
    email: Unconfirmed[str] | None = None
    date_registered: datetime | None = None
    administrative_methods: list[str] | None = None
    token_scopes: list[str] | None = None
    is_verified: Unconfirmed[bool] | None = None
