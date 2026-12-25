from ..models import GuideChapter, GuideEntry, GuidePage
from .base import Fields, Service


class GuideService(Service):
    """
    The guide of the university: chapters with pages and entries.
    """

    async def get_guide(
        self,
        lang: str,
        fields: Fields = None,
    ) -> list[GuideChapter]:
        """
        Get the whole guide: its chapters with their pages.

        USOS API: `guide/guide <https://apps.usos.pwr.edu.pl/developers/api/services/guide/#guide>`__.

        :param lang: The language of the user, ``pl`` or ``en``.
        :param fields: The fields you want to get.
        :return: The guide chapters.
        """
        response = await self.connection.post(
            "services/guide/guide", lang=lang, fields=fields
        )
        return [GuideChapter.model_validate(item) for item in response]

    async def get_chapter(
        self,
        chapter_id: str,
        lang: str | None = None,
        fields: Fields = None,
    ) -> GuideChapter:
        """
        Get a chapter.

        USOS API: `guide/chapter <https://apps.usos.pwr.edu.pl/developers/api/services/guide/#chapter>`__.

        :param chapter_id: ID of the chapter.
        :param lang: The language that decides about the order, ``pl`` or ``en``; Polish if left out.
        :param fields: The fields you want to get.
        :return: The guide chapter.
        """
        response = await self.connection.post(
            "services/guide/chapter", chapter_id=chapter_id, lang=lang, fields=fields
        )
        return GuideChapter.model_validate(response)

    async def get_chapters(
        self,
        chapter_ids: list[str],
        lang: str | None = None,
        fields: Fields = None,
    ) -> dict[str, GuideChapter]:
        """
        Get several chapters.

        USOS API: `guide/chapters <https://apps.usos.pwr.edu.pl/developers/api/services/guide/#chapters>`__.

        :param chapter_ids: IDs of the chapters.
        :param lang: The language that decides about the order, ``pl`` or ``en``; Polish if left out.
        :param fields: The fields you want to get.
        :return: The guide chapters by ID; those that do not exist are left out.
        """
        response = await self.connection.post(
            "services/guide/chapters", chapter_ids=chapter_ids, lang=lang, fields=fields
        )
        return {
            key: GuideChapter.model_validate(value)
            for key, value in response.items()
            if value is not None
        }

    async def get_page(
        self,
        page_id: str,
        lang: str | None = None,
        fields: Fields = None,
    ) -> GuidePage:
        """
        Get a page.

        USOS API: `guide/page <https://apps.usos.pwr.edu.pl/developers/api/services/guide/#page>`__.

        :param page_id: ID of the page.
        :param lang: The language that decides about the order, ``pl`` or ``en``; Polish if left out.
        :param fields: The fields you want to get.
        :return: The guide page.
        """
        response = await self.connection.post(
            "services/guide/page", page_id=page_id, lang=lang, fields=fields
        )
        return GuidePage.model_validate(response)

    async def get_pages(
        self,
        page_ids: list[str],
        lang: str | None = None,
        fields: Fields = None,
    ) -> dict[str, GuidePage]:
        """
        Get several pages.

        USOS API: `guide/pages <https://apps.usos.pwr.edu.pl/developers/api/services/guide/#pages>`__.

        :param page_ids: IDs of the pages.
        :param lang: The language that decides about the order, ``pl`` or ``en``; Polish if left out.
        :param fields: The fields you want to get.
        :return: The guide pages by ID; those that do not exist are left out.
        """
        response = await self.connection.post(
            "services/guide/pages", page_ids=page_ids, lang=lang, fields=fields
        )
        return {
            key: GuidePage.model_validate(value)
            for key, value in response.items()
            if value is not None
        }

    async def get_entry(
        self,
        entry_id: str,
        lang: str | None = None,
        fields: Fields = None,
    ) -> GuideEntry:
        """
        Get an entry.

        USOS API: `guide/entry <https://apps.usos.pwr.edu.pl/developers/api/services/guide/#entry>`__.

        :param entry_id: ID of the entry.
        :param lang: The language that decides about the order, ``pl`` or ``en``; Polish if left out.
        :param fields: The fields you want to get.
        :return: The guide entry.
        """
        response = await self.connection.post(
            "services/guide/entry", entry_id=entry_id, lang=lang, fields=fields
        )
        return GuideEntry.model_validate(response)

    async def get_entries(
        self,
        entry_ids: list[str],
        lang: str | None = None,
        fields: Fields = None,
    ) -> dict[str, GuideEntry]:
        """
        Get several entries.

        USOS API: `guide/entries <https://apps.usos.pwr.edu.pl/developers/api/services/guide/#entries>`__.

        :param entry_ids: IDs of the entries.
        :param lang: The language that decides about the order, ``pl`` or ``en``; Polish if left out.
        :param fields: The fields you want to get.
        :return: The guide entries by ID; those that do not exist are left out.
        """
        response = await self.connection.post(
            "services/guide/entries", entry_ids=entry_ids, lang=lang, fields=fields
        )
        return {
            key: GuideEntry.model_validate(value)
            for key, value in response.items()
            if value is not None
        }
