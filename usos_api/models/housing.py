from datetime import datetime
from typing import Optional

from .user import User
from .base import Unconfirmed, USOSModel
from .lang_dict import LangDict


class AllocationPeriod(USOSModel):
    """
    Class representing a period for which places in dormitories are given.
    """

    described_by = ("housing/allocation_period",)

    id: str | None = None
    term_id: str | None = None
    status_name: LangDict | None = None
    status_desc: LangDict | None = None
    start_date: datetime | None = None
    end_date: datetime | None = None


class DormitoryRoomType(USOSModel):
    """
    Class representing a type of rooms in dormitories.
    """

    described_by = ("housing/dormroom_type",)

    id: str | None = None
    name: LangDict | None = None


class ResidentType(USOSModel):
    """
    Class representing a type of residents of dormitories.
    """

    described_by = ("housing/resident_type",)

    id: str | None = None
    name: LangDict | None = None


class Dormitory(USOSModel):
    """
    Class representing a dormitory.
    """

    described_by = ("housing/dormitory",)

    id: str | None = None
    name: LangDict | None = None
    short_name: LangDict | None = None
    can_i_manage: bool | None = None
    dormrooms: Optional[list["DormitoryRoom"]] = None


class DormitoryRoom(USOSModel):
    """
    Class representing a room in a dormitory.
    """

    described_by = ("housing/dormroom",)

    id: str | None = None
    number: Unconfirmed[str] | None = None
    type: DormitoryRoomType | None = None
    dormitory: Dormitory | None = None
    capacity: int | None = None


class DormitoryAssignment(USOSModel):
    """
    Class representing a place in a dormitory that was given to a user.
    """

    described_by = ("housing/assignment",)

    id: str | None = None
    user: User | None = None
    dormitory: Dormitory | None = None
    resident_type: ResidentType | None = None
    dormroom_type: DormitoryRoomType | None = None
    allocation_period: AllocationPeriod | None = None
    number_of_places: Unconfirmed[int] | None = None
    assigned_from: datetime | None = None
    expiry_date: datetime | None = None
    can_i_extend: bool | None = None
    why_cant_i_extend: LangDict | None = None
    assigned_to: datetime | None = None
    trustee_name: LangDict | None = None
    residences: Optional[list["DormitoryResidence"]] = None


class DormitoryResidence(USOSModel):
    """
    Class representing the stay of a user in a room of a dormitory.
    """

    described_by = ("housing/residence",)

    id: str | None = None
    assignment: DormitoryAssignment | None = None
    user: User | None = None
    dormroom: DormitoryRoom | None = None
    check_in_date: datetime | None = None
    check_out_date: datetime | None = None
    resident_type: ResidentType | None = None
