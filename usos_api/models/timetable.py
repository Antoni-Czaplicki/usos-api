from datetime import datetime

from .base import Unconfirmed, USOSModel
from .lang_dict import LangDict


class Activity(USOSModel):
    """
    An activity in a timetable: a class, a meeting or an exam.
    """

    described_by = ("tt/classgroup",)

    type: Unconfirmed[str] | None = None
    start_time: datetime | None = None
    end_time: datetime | None = None
    name: LangDict | None = None
    url: str | None = None
    course_id: str | None = None
    course_name: LangDict | None = None
    classtype_name: LangDict | None = None
    lecturer_ids: list[str] | None = None
    group_number: Unconfirmed[int] | None = None
    classgroup_profile_url: str | None = None
    building_name: LangDict | None = None
    building_id: str | None = None
    room_number: Unconfirmed[str] | None = None
    room_id: str | None = None
    unit_id: str | None = None
    classtype_id: str | None = None
    cgwm_id: str | None = None
    frequency: str | None = None
    sm_id: str | None = None
    related_user_ids: list[str] | None = None
    slot_number: Unconfirmed[int] | None = None
