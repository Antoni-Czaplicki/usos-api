from datetime import datetime
from typing import Any

from .user import User
from .user_group import PrimaryGroup
from .base import Unconfirmed, USOSModel
from .lang_dict import LangDict


class EventSubscription(USOSModel):
    """
    Class representing an order to send events to the address of an application.
    """

    described_by = ("events/subscriptions",)

    id: str | None = None
    event_type: Unconfirmed[str] | None = None
    callback_url: str | None = None


class NotificationChannel(USOSModel):
    """
    Class representing a way to notify users, for example e-mail.
    """

    described_by = ("events2/notification_channels_index",)

    id: str | None = None
    name: LangDict | None = None
    description: LangDict | None = None


class Statement(USOSModel):
    """
    Class representing a message of the university to a group of users.
    """

    described_by = ("events2/statement",)

    id: str | None = None
    primary_group: PrimaryGroup | None = None
    title: LangDict | None = None
    content: LangDict | None = None
    is_calendar: bool | None = None
    location: dict[str, Any] | None = None
    start: datetime | None = None
    end: datetime | None = None
    send_after: Unconfirmed[datetime] | None = None
    sent_at: Unconfirmed[datetime] | None = None
    is_personal: bool | None = None
    statement_type: Unconfirmed[str] | None = None
    recipients: list[User] | None = None
