from datetime import datetime

from .geo import Room
from .group import Group
from .programme import Faculty
from .term import Term
from .user import User
from .base import USOSModel, Unconfirmed
from .lang_dict import LangDict


class MeetingReason(USOSModel):
    """
    Class representing a reason for a meeting or for turning somebody down.
    """

    described_by = ("meetings/substantiation",)

    id: str | None = None
    name: LangDict | None = None
    message: LangDict | None = None
    type: str | None = None
    faculty: Faculty | None = None


class Meeting(USOSModel):
    """
    Class representing a kind of meetings for which students sign up, for example office hours.
    """

    described_by = ("meetings/meeting",)

    id: str | None = None
    name: LangDict | None = None
    comment: LangDict | None = None
    faculty: Faculty | None = None
    term: Term | None = None
    lecturer: User | None = None
    open: bool | None = None
    can_i_attend: bool | None = None
    state: str | None = None
    substantiation_mode: str | None = None
    auto_accept: bool | None = None
    groups: list[Group] | None = None
    soonest_datetime: datetime | None = None


class MeetingDate(USOSModel):
    """
    Class representing one date of a meeting.
    """

    described_by = ("meetings/meeting_date",)

    id: str | None = None
    comment: LangDict | None = None
    start_time: datetime | None = None
    end_time: datetime | None = None
    registration_start_time: datetime | None = None
    registration_end_time: datetime | None = None
    seats_limit: Unconfirmed[int] | None = None
    reserve_seats_limit: Unconfirmed[int] | None = None
    meeting: Meeting | None = None
    registered_participants_count: Unconfirmed[int] | None = None
    accepted_participants_count: Unconfirmed[int] | None = None
    waiting_participants_count: Unconfirmed[int] | None = None
    user_status: str | None = None
    can_i_sign_up: bool | None = None
    can_i_sign_out: bool | None = None
    room: Room | None = None


class MeetingNote(USOSModel):
    """
    Class representing a note that a lecturer wrote about a participant.
    """

    described_by = ("meetings/note",)

    id: str | None = None
    faculty: Faculty | None = None
    term: Term | None = None
    user: User | None = None
    creation_date: datetime | None = None
    private_note: str | None = None
    public_note: str | None = None


class MeetingParticipant(USOSModel):
    """
    Class representing a person who signed up for a date of a meeting.
    """

    described_by = ("meetings/participant",)

    id: str | None = None
    is_external: bool | None = None
    user: User | None = None
    meeting_date: MeetingDate | None = None
    external_first_name: Unconfirmed[str] | None = None
    external_last_name: Unconfirmed[str] | None = None
    external_email: Unconfirmed[str] | None = None
    external_contact: Unconfirmed[str] | None = None
    status: str | None = None
    is_reserve: bool | None = None
    lecturer_actions: Unconfirmed[list[str]] | None = None
    user_actions: Unconfirmed[list[str]] | None = None
    public_notes: list[MeetingNote] | None = None
    private_notes: list[MeetingNote] | None = None
    substantiation: MeetingReason | None = None
    rejection_substantiation: MeetingReason | None = None
    substantiation_message: Unconfirmed[str] | None = None
    rejection_substantiation_message: Unconfirmed[str] | None = None
    number_in_queue: int | None = None


class MeetingNoteContent(USOSModel):
    """
    Class representing the text of a private or a public note about a user.
    """

    described_by = ("meetings/get_note",)

    id: str | None = None
    creation_date: datetime | None = None
    content: Unconfirmed[str] | None = None
