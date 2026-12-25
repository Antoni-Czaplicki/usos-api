from ..models import Faculty, FacultyMatch, Page
from .base import Fields, Service


class FacultyService(Service):
    """
    Faculties and other units of the university.
    """

    async def get_faculty(
        self,
        fac_id: str,
        fields: Fields = None,
    ) -> Faculty:
        """
        Get a faculty.

        USOS API: `fac/faculty <https://apps.usos.pwr.edu.pl/developers/api/services/fac/#faculty>`__.

        :param fac_id: ID of the faculty.
        :param fields: The fields you want to get.
        :return: The faculty.
        """
        response = await self.connection.post(
            "services/fac/faculty", fac_id=fac_id, fields=fields
        )
        return Faculty.model_validate(response)

    async def get_faculties(
        self,
        fac_ids: list[str],
        fields: Fields = None,
    ) -> dict[str, Faculty]:
        """
        Get several faculties.

        USOS API: `fac/faculties <https://apps.usos.pwr.edu.pl/developers/api/services/fac/#faculties>`__.

        :param fac_ids: Pipe-separated list of faculty IDs.
        :param fields: The fields you want to get.
        :return: The faculties by ID; those that do not exist are left out.
        """
        response = await self.connection.post(
            "services/fac/faculties", fac_ids=fac_ids, fields=fields
        )
        return {
            key: Faculty.model_validate(value)
            for key, value in response.items()
            if value is not None
        }

    async def search_faculties(
        self,
        lang: str,
        query: str,
        visibility: str | None = None,
        num: int | None = None,
        start: int | None = None,
        fields: Fields = None,
    ) -> Page[FacultyMatch]:
        """
        Search the faculties by name or code.

        USOS API: `fac/search <https://apps.usos.pwr.edu.pl/developers/api/services/fac/#search>`__.

        :param lang: The language of the user, ``pl`` or ``en``.
        :param query: The text to search for.
        :param visibility: One of: ``public``, ``all``; the API uses public if left out.
        :param num: The number of results, usually at most 20.
        :param start: The index of the first result, 0 by default.
        :param fields: The fields you want to get.
        :return: The faculty matches found, one page at a time.
        """
        response = await self.connection.post(
            "services/fac/search",
            lang=lang,
            query=query,
            visibility=visibility,
            num=num,
            start=start,
            fields=fields,
        )
        return Page[FacultyMatch].model_validate(response)

    async def get_subfaculty_ids(
        self,
        fac_id: str,
    ) -> list[str]:
        """
        Get the IDs of all units below a faculty.

        USOS API: `fac/subfaculties_deep <https://apps.usos.pwr.edu.pl/developers/api/services/fac/#subfaculties_deep>`__.

        :param fac_id: ID of the faculty.
        :return: The IDs of the units, without the faculty itself.
        """
        response: list[str] = await self.connection.post(
            "services/fac/subfaculties_deep", fac_id=fac_id
        )
        return response

    async def resolve_faculty_pattern(
        self,
        facpattern: str,
    ) -> list[str]:
        """
        Get the IDs of the faculties that a pattern stands for.

        USOS API: `fac/resolve_facpattern <https://apps.usos.pwr.edu.pl/developers/api/services/fac/#resolve_facpattern>`__.

        :param facpattern: The pattern, in the format that the USOS API calls ``facpattern``.
        :return: The IDs of the faculties.
        """
        response: list[str] = await self.connection.post(
            "services/fac/resolve_facpattern", facpattern=facpattern
        )
        return response

    async def get_factsheet(
        self,
        fac_id: str,
    ) -> bytes:
        """
        Get the information for exchange students as a PDF file.

        USOS API: `fac/factsheet_get <https://apps.usos.pwr.edu.pl/developers/api/services/fac/#factsheet_get>`__.

        :param fac_id: ID of the faculty.
        :return: The content of the file.
        """
        return await self.connection.download(
            "services/fac/factsheet_get", fac_id=fac_id
        )
