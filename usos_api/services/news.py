from datetime import datetime

from ..models import Article, ArticleCategory, ArticleMatch, Page
from .base import Fields, Service


class NewsService(Service):
    """
    News of the university.
    """

    async def search_articles(
        self,
        from_date: datetime | None = None,
        facpattern: str | None = None,
        category_ids: list[str] | None = None,
        num: int | None = None,
        start: int | None = None,
        fields: Fields = None,
    ) -> Page[ArticleMatch]:
        """
        Get the latest articles that fit simple filters.

        USOS API: `news/search <https://apps.usos.pwr.edu.pl/developers/api/services/news/#search>`__.

        :param from_date: Only articles published at this time or later.
        :param facpattern: Only articles of the faculties that match this pattern, in the format that the USOS API calls ``facpattern``.
        :param category_ids: Only articles in these categories.
        :param num: The number of results, at most 100; 6 if left out.
        :param start: The index of the first result, 0 by default.
        :param fields: The fields you want to get.
        :return: The article matches found, one page at a time.
        """
        response = await self.connection.post(
            "services/news/search",
            from_date=from_date,
            facpattern=facpattern,
            category_ids=category_ids,
            num=num,
            start=start,
            fields=fields,
        )
        return Page[ArticleMatch].model_validate(response)

    async def get_article(
        self,
        article_id: str,
        fields: Fields = None,
    ) -> Article:
        """
        Get an article.

        USOS API: `news/article <https://apps.usos.pwr.edu.pl/developers/api/services/news/#article>`__.

        :param article_id: ID of the article.
        :param fields: The fields you want to get.
        :return: The article.
        """
        response = await self.connection.post(
            "services/news/article", article_id=article_id, fields=fields
        )
        return Article.model_validate(response)

    async def get_articles(
        self,
        article_ids: list[str],
        fields: Fields = None,
    ) -> dict[str, Article]:
        """
        Get several articles.

        USOS API: `news/articles <https://apps.usos.pwr.edu.pl/developers/api/services/news/#articles>`__.

        :param article_ids: IDs of the articles.
        :param fields: The fields you want to get.
        :return: The articles by ID; those that do not exist are left out.
        """
        response = await self.connection.post(
            "services/news/articles", article_ids=article_ids, fields=fields
        )
        return {
            key: Article.model_validate(value)
            for key, value in response.items()
            if value is not None
        }

    async def get_categories_index(
        self,
        fields: Fields = None,
    ) -> list[ArticleCategory]:
        """
        Get all categories of articles.

        USOS API: `news/category_index <https://apps.usos.pwr.edu.pl/developers/api/services/news/#category_index>`__.

        :param fields: The fields you want to get.
        :return: The article categories.
        """
        response = await self.connection.post(
            "services/news/category_index", fields=fields
        )
        return [ArticleCategory.model_validate(item) for item in response]
