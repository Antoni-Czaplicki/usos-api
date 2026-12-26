from .base import Unconfirmed, USOSModel
from .lang_dict import LangDict


class PhoneType(USOSModel):
    """
    Class representing a type of phone, for example a fax.
    """

    described_by = ("phones/phone_type",)

    id: Unconfirmed[str] | None = None
    description: Unconfirmed[LangDict] | None = None


class PhoneNumber(USOSModel):
    """
    Class representing a phone number of the university.
    """

    described_by = ("phones/phone_number",)

    number: str | None = None  # As written by a person, it may contain notes
    comment: LangDict | None = None
    phone_type: PhoneType | None = None
