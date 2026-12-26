from datetime import datetime
from typing import Any, Optional

from .user import User
from .user_group import PrimaryGroup
from .base import USOSModel, Unconfirmed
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
    statement_type: str | None = None
    recipients: list[User] | None = None


class NotificationSchedule(USOSModel):
    """
    Class representing how often notifications are sent.
    """

    described_by = ("events2/notifications_schedule",)

    id: str | None = None
    name: LangDict | None = None
    days: Unconfirmed[int] | None = None


class EventTypeSchedule(USOSModel):
    """
    Class representing a schedule that can be chosen for a type of events.
    """

    described_by = ("events2/event_type_schedule",)

    id: str | None = None
    schedule: NotificationSchedule | None = None
    is_enabled: bool | None = None


class EventType(USOSModel):
    """
    Class representing a type of events about which users are notified.
    """

    described_by = ("events2/event_type",)

    id: str | None = None
    name: LangDict | None = None
    description: LangDict | None = None
    is_enabled: bool | None = None
    is_mandatory: bool | None = None
    send_by_default: bool | None = None
    default_message: Unconfirmed[LangDict] | None = None
    channels: Optional[list["EventChannel"]] = None
    schedules: list[EventTypeSchedule] | None = None


class DistributionChannel(USOSModel):
    """
    Class representing a way to notify users about one type of events.
    """

    described_by = ("events2/distribution_channel",)

    id: str | None = None
    event_type: EventType | None = None
    name: Unconfirmed[LangDict] | None = None


class EventPreference(USOSModel):
    """
    Class representing the choice of the current user for a type of events.
    """

    described_by = ("events2/event_preference",)

    id: str | None = None
    schedule: EventTypeSchedule | None = None
    is_enabled: bool | None = None
    event_channel: Optional["EventChannel"] = None


class EventChannelPreference(USOSModel):
    """
    Class representing the choice of the current user for one way of notifying.
    """

    described_by = ("events2/event_channel_preference",)

    is_enabled: bool | None = None
    schedule: Unconfirmed[EventTypeSchedule] | None = None


class EventChannel(USOSModel):
    """
    Class representing the settings of one way of notifying for one type of events.
    """

    described_by = ("events2/event_channel",)

    id: str | None = None
    channel: DistributionChannel | None = None
    event_type: EventType | None = None
    is_enabled: bool | None = None
    is_mandatory: Unconfirmed[bool] | None = None
    send_by_default: Unconfirmed[bool] | None = None
    # The reference does not say if this is one object or a list.
    user_preferences: EventPreference | list[EventPreference] | None = None


class NotifierStatus(USOSModel):
    """
    Class representing the queue of events that USOS API sends to applications.
    """

    described_by = ("events/notifier_status",)

    daemon_running: bool | None = None
    total_pending_events_count: Unconfirmed[int] | None = None


class RegisteredDevice(USOSModel):
    """
    Class representing a device that gets the notifications of a user.
    """

    described_by = ("events/registered_fcm_tokens",)

    instance_id: str | None = None
    instance_name: Unconfirmed[str] | None = None
    fcm_registration_token: Unconfirmed[str] | None = None
    last_success: Unconfirmed[datetime] | None = None
