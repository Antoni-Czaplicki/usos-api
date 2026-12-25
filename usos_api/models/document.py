from datetime import datetime

from .base import Unconfirmed, USOSModel
from .lang_dict import LangDict


class Document(USOSModel):
    """
    Class representing an official document sent to a user, for example a decision.
    """

    described_by = ("adm_documents/document",)

    id: str | None = None
    published_date: Unconfirmed[datetime] | None = None
    delivered_date: Unconfirmed[datetime] | None = None
    id_blobbox: str | None = None
    actions: list[str] | None = None
    name: LangDict | None = None
    status: LangDict | None = None
    type: Unconfirmed[str] | None = None
    type_name: LangDict | None = None
