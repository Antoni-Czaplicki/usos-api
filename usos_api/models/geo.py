from typing import TYPE_CHECKING, Optional

from .base import Unconfirmed, USOSModel
from .lang_dict import LangDict
from .phone import PhoneNumber
from .programme import Faculty

if TYPE_CHECKING:
    from .user import User


class Location(USOSModel):
    """
    Class representing a place on the map, in degrees.
    """

    described_by = ("geo/building2.location",)

    long: float | None = None
    lat: float | None = None


class MarkerStyle(USOSModel):
    """
    Class representing the style that an institution suggests for the map marker of a building.
    """

    described_by = ("geo/building2.marker_style",)

    color: str | None = None


class Building(USOSModel):
    """
    Class representing a building.
    """

    described_by = ("geo/building2",)

    id: str | None = None
    name: LangDict | None = None
    profile_url: str | None = None
    postal_address: str | None = None
    campus_name: LangDict | None = None
    erp_id: str | None = None  # Replaced by hr_id
    hr_id: str | None = None
    location: Location | None = None
    marker_style: MarkerStyle | None = None
    phone_numbers: list[str] | None = None
    static_map_urls: dict[str, str | None] | None = None
    photo_urls: dict[str, str | None] | None = None
    related_faculties: list[Faculty] | None = None
    all_phone_numbers: list[PhoneNumber] | None = None
    rooms: list["Room"] | None = None


class RoomAttribute(USOSModel):
    """
    Class representing something a room offers, for example a projector.
    """

    described_by = ("geo/room.attributes",)

    id: str | None = None
    description: LangDict | None = None
    count: Unconfirmed[int] | None = None


class Room(USOSModel):
    """
    Class representing a room.
    """

    described_by = ("geo/room",)

    id: str | None = None
    number: str | None = None
    building_id: str | None = None
    building_name: LangDict | None = None
    building: Optional[Building] = None
    type: str | None = None  # didactics_room, …
    capacity: int | None = None
    attributes: list[RoomAttribute] | None = None
    staff: list["User"] | None = None
