from datetime import datetime

from .programme import Faculty
from .base import Unconfirmed, USOSModel
from .lang_dict import LangDict


class ArticleCategory(USOSModel):
    """
    Class representing a category of articles.
    """

    described_by = ("news/category_index",)

    id: str | None = None
    name: LangDict | None = None


class ArticleEvent(USOSModel):
    """
    Class representing the event that an article is about.
    """

    described_by = ("news/article.event",)

    start_date: datetime | None = None
    end_date: datetime | None = None
    city: str | None = None
    address: str | None = None
    geo_lat: float | None = None
    geo_long: Unconfirmed[float] | None = None


class Article(USOSModel):
    """
    Class representing an article in the news of the university. The texts contain HTML: clean it before you show it.
    """

    described_by = ("news/article",)

    id: str | None = None
    author: LangDict | None = None
    publication_date: datetime | None = None
    title: LangDict | None = None
    headline_html: LangDict | None = None
    content_html: LangDict | None = None
    expiry_date: datetime | None = None
    category: ArticleCategory | None = None
    faculty: Unconfirmed[Faculty] | None = None
    image_urls: dict[str, str | None] | None = None
    image_description: LangDict | None = None
    event: ArticleEvent | None = None


class ArticleMatch(USOSModel):
    """
    Class representing an article that was found in a search.
    """

    described_by = ("news/search.items",)

    article: Article | None = None
