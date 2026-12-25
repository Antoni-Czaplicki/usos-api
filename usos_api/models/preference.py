from typing import Optional

from .base import Unconfirmed, USOSModel
from .lang_dict import LangDict


class PreferenceItem(USOSModel):
    """
    Class representing a value that can be chosen for a preference.
    """

    described_by = ("uprefs/preference.list_items",)

    value: Unconfirmed[str] | None = None
    title: LangDict | None = None
    summary: LangDict | None = None


class Preference(USOSModel):
    """
    Class representing a preference of a user, or a group of preferences.
    """

    described_by = ("uprefs/preference",)

    id: str | None = None
    type: Unconfirmed[str] | None = None
    title: LangDict | None = None
    summary: LangDict | None = None
    enabled: bool | None = None
    value: Unconfirmed[bool | str] | None = None
    list_items: Unconfirmed[list[PreferenceItem]] | None = None
    entries: Optional[list["Preference"]] = None
