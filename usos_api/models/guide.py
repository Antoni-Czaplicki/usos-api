from typing import Optional

from .base import Unconfirmed, USOSModel
from .lang_dict import LangDict


class GuideEntry(USOSModel):
    """
    Class representing an entry on a page of the guide.
    """

    described_by = ("guide/entry",)

    id: str | None = None
    title: Unconfirmed[LangDict] | None = None
    content: LangDict | None = None
    page: Optional["GuidePage"] = None
    image_urls: Unconfirmed[dict[str, str | None]] | None = None


class GuidePage(USOSModel):
    """
    Class representing a page of the guide.
    """

    described_by = ("guide/page",)

    id: str | None = None
    title: Unconfirmed[LangDict] | None = None
    entries: list[GuideEntry] | None = None
    chapter: Optional["GuideChapter"] = None


class GuideChapter(USOSModel):
    """
    Class representing a chapter of the guide.
    """

    described_by = ("guide/chapter",)

    id: str | None = None
    title: LangDict | None = None
    pages: list[GuidePage] | None = None
