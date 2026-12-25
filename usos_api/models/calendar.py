from datetime import datetime

from .programme import Faculty
from .base import Unconfirmed, USOSModel
from .lang_dict import LangDict


class CalendarEvent(USOSModel):
    """
    Class representing an event in the academic calendar, for example a break.
    """

    described_by = ("calendar/calendar_event",)

    id: Unconfirmed[str] | None = None
    name: LangDict | None = None
    start_date: datetime | None = None
    end_date: datetime | None = None
    faculty: Faculty | None = None
    type: Unconfirmed[str] | None = None
    is_day_off: bool | None = None
