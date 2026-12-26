from datetime import datetime

from .base import Unconfirmed, USOSModel


class SharedFile(USOSModel):
    """
    Class representing what a link to a file of USOS API stands for.
    """

    described_by = ("fileshare/parse_link",)

    consumer_key: str | None = None
    user_id: Unconfirmed[str] | None = None
    blob_id: Unconfirmed[str] | None = None
    filename: Unconfirmed[str] | None = None
    prefer_save: bool | None = None
    content_type: Unconfirmed[str] | None = None
    date_blob_created: datetime | None = None
