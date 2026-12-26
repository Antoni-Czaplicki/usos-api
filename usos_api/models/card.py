from datetime import date, datetime

from .user import User
from .base import USOSModel, Unconfirmed
from .lang_dict import LangDict


class Card(USOSModel):
    """
    Class representing an ID card of a student or a staff member.
    """

    described_by = ("cards/card",)

    user: User | None = None
    id: str | None = None
    contact_chip_uid: str | None = None
    contactless_chip_uid: str | None = None
    barcode_number: Unconfirmed[str] | None = None
    type: str | None = None
    expiration_date: Unconfirmed[datetime] | None = None
    date_of_issue: Unconfirmed[datetime] | None = None
    student_number: Unconfirmed[str] | None = None


class MobileCardOrder(USOSModel):
    """
    Class representing an order of a student card for the mObywatel application. The token and the pass are secret.
    """

    described_by = ("cards/mcard_order2",)

    id: str | None = None
    order_date: datetime | None = None
    status: str | None = None
    token: Unconfirmed[str] | None = None
    distribution_pass: Unconfirmed[str] | None = None
    student_number: Unconfirmed[str] | None = None
    expiration_date: Unconfirmed[datetime] | None = None


class MobileCard(USOSModel):
    """
    Class representing the student card of a user in the mObywatel application.
    """

    described_by = ("cards/mcard2",)

    why_cannot_order: LangDict | None = None
    why_cannot_revoke: LangDict | None = None
    expected_expiration_date: Unconfirmed[datetime] | None = None
    latest_order: MobileCardOrder | None = None
    orders: list[MobileCardOrder] | None = None


class CardData(USOSModel):
    """
    Class representing what is written on the chip of a student card.
    """

    described_by = ("cards/student_card_data",)

    certificate: Unconfirmed[str] | None = None
    system_key: Unconfirmed[str] | None = None
    card_key: Unconfirmed[str] | None = None
    structure: Unconfirmed[str] | None = None
    expiration_date: Unconfirmed[date] | None = None
    date_of_write: Unconfirmed[datetime] | None = None
    student_number: Unconfirmed[str] | None = None
    can_be_written: bool | None = None
    card: Card | None = None
