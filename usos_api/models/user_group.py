from typing import Optional

from .user import User
from .base import Unconfirmed, USOSModel
from .lang_dict import LangDict


class PrimaryGroup(USOSModel):
    """
    Class representing a group of people that USOS makes itself, for example all students of a programme.
    """

    described_by = ("prgroups/primary_group",)

    id: str | None = None
    access: Unconfirmed[str] | None = None
    auto_assigned: Unconfirmed[bool] | None = None
    admin_access: Unconfirmed[str] | None = None
    name: LangDict | None = None
    subgroups: Optional[list["PrimaryGroup"]] = None
    subgroups_deep: Optional[list["PrimaryGroup"]] = None
    users: list[User] | None = None


class CustomGroup(USOSModel):
    """
    Class representing a group of people that a user has made, for example for e-mails.
    """

    described_by = ("csgroups/custom_group",)

    id: str | None = None
    name: Unconfirmed[str] | None = None
    primary_groups: list[PrimaryGroup] | None = None
    custom_groups: Optional[list["CustomGroup"]] = None
    users: list[User] | None = None
    emails: list[str] | None = None
