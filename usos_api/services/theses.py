from ..models import DiplomaExamReport, Page, Thesis, ThesisMatch
from .base import Fields, Service


class ThesisService(Service):
    """
    Theses and the reports of diploma exams.
    """

    async def get_thesis(
        self,
        thesis_id: str,
        fields: Fields = None,
    ) -> Thesis:
        """
        Get a thesis.

        USOS API: `theses/thesis <https://apps.usos.pwr.edu.pl/developers/api/services/theses/#thesis>`__.

        :param thesis_id: ID of the thesis.
        :param fields: The fields you want to get.
        :return: The thesis.
        """
        response = await self.connection.post(
            "services/theses/thesis", ths_id=thesis_id, fields=fields
        )
        return Thesis.model_validate(response)

    async def get_theses(
        self,
        thesis_ids: list[str],
        fields: Fields = None,
    ) -> dict[str, Thesis]:
        """
        Get several theses.

        USOS API: `theses/theses <https://apps.usos.pwr.edu.pl/developers/api/services/theses/#theses>`__.

        :param thesis_ids: IDs of the theses.
        :param fields: The fields you want to get.
        :return: The theses by ID; those that do not exist are left out.
        """
        response = await self.connection.post(
            "services/theses/theses",
            ths_ids=thesis_ids,
            fields=fields or "id|type|title",
        )
        return {
            key: Thesis.model_validate(value)
            for key, value in response.items()
            if value is not None
        }

    async def search_theses(
        self,
        lang: str,
        query: str | None = None,
        thesis_types: list[str] | None = None,
        fac_ids: list[str] | None = None,
        num: int | None = None,
        start: int | None = None,
        fields: Fields = None,
    ) -> Page[ThesisMatch]:
        """
        Search the theses by title, keyword or person.

        USOS API: `theses/search <https://apps.usos.pwr.edu.pl/developers/api/services/theses/#search>`__.

        :param lang: The language of the user, ``pl`` or ``en``.
        :param query: The text to search for: the title, a keyword or a person.
        :param thesis_types: Types of theses: ``doctoral``, ``master``, ``licentiate``, ``engineer``, ``postgraduate``; all if left out.
        :param fac_ids: Only theses submitted to these faculties.
        :param num: The number of results, usually at most 20.
        :param start: The index of the first result, 0 by default.
        :param fields: The fields you want to get.
        :return: The thesis matches found, one page at a time.
        """
        response = await self.connection.post(
            "services/theses/search",
            lang=lang,
            query=query,
            type=thesis_types,
            fac_ids=fac_ids,
            num=num,
            start=start,
            fields=fields,
        )
        return Page[ThesisMatch].model_validate(response)

    async def get_user_theses(
        self,
        user_id: str | int,
        fields: Fields = None,
    ) -> list[Thesis]:
        """
        Get the theses that a user wrote.

        USOS API: `theses/user <https://apps.usos.pwr.edu.pl/developers/api/services/theses/#user>`__.

        :param user_id: ID of the user.
        :param fields: The fields you want to get.
        :return: The theses.
        """
        selector = (
            fields
            if isinstance(fields, str)
            else "|".join(fields or ["id", "type", "title"])
        )
        response = await self.connection.post(
            "services/theses/user",
            user_id=user_id,
            fields=f"authored_theses[{selector}]",
        )
        return [Thesis.model_validate(item) for item in response["authored_theses"]]

    async def get_theses_of_users(
        self,
        user_ids: list[str] | list[int],
        fields: Fields = None,
    ) -> dict[str, list[Thesis]]:
        """
        Get the theses that several users wrote.

        USOS API: `theses/users <https://apps.usos.pwr.edu.pl/developers/api/services/theses/#users>`__.

        :param user_ids: IDs of the users.
        :param fields: The fields of the theses you want to get.
        :return: The theses by the ID of the user; users that do not exist are left out.
        """
        selector = (
            fields
            if isinstance(fields, str)
            else "|".join(fields or ["id", "type", "title"])
        )
        response = await self.connection.post(
            "services/theses/users",
            user_ids=user_ids,
            fields=f"authored_theses[{selector}]",
        )
        return {
            key: [Thesis.model_validate(item) for item in value["authored_theses"]]
            for key, value in response.items()
            if value is not None
        }

    async def add_to_search_history(
        self,
        thesis_id: str,
    ) -> None:
        """
        Remember a thesis, so that searches of the current user show it first.

        USOS API: `theses/search_history_affect <https://apps.usos.pwr.edu.pl/developers/api/services/theses/#search_history_affect>`__.

        :param thesis_id: ID of the thesis.
        """
        await self.connection.post(
            "services/theses/search_history_affect", ths_id=thesis_id
        )

    async def get_signable_exam_reports(
        self,
        fields: Fields = None,
    ) -> list[DiplomaExamReport]:
        """
        Get the reports of diploma exams that the current user can sign.

        USOS API: `theses/signable_reports <https://apps.usos.pwr.edu.pl/developers/api/services/theses/#signable_reports>`__, scopes: ``staff_perspective``.

        :param fields: The fields you want to get.
        :return: The diploma exam reports.
        """
        response = await self.connection.post(
            "services/theses/signable_reports", fields=fields
        )
        return [DiplomaExamReport.model_validate(item) for item in response]

    async def get_exam_report(
        self,
        report_id: str,
        fields: Fields = None,
    ) -> DiplomaExamReport:
        """
        Get the report of a diploma exam.

        USOS API: `theses/exam_report <https://apps.usos.pwr.edu.pl/developers/api/services/theses/#exam_report>`__, scopes: ``staff_perspective``.

        :param report_id: ID of the report.
        :param fields: The fields you want to get.
        :return: The diploma exam report.
        """
        response = await self.connection.post(
            "services/theses/exam_report", report_id=report_id, fields=fields
        )
        return DiplomaExamReport.model_validate(response)

    async def get_exam_reports(
        self,
        report_ids: list[str],
        fields: Fields = None,
    ) -> dict[str, DiplomaExamReport]:
        """
        Get the reports of several diploma exams.

        USOS API: `theses/exam_reports <https://apps.usos.pwr.edu.pl/developers/api/services/theses/#exam_reports>`__, scopes: ``staff_perspective``.

        :param report_ids: IDs of the reports.
        :param fields: The fields you want to get.
        :return: The diploma exam reports by ID; those that do not exist are left out.
        """
        response = await self.connection.post(
            "services/theses/exam_reports", report_ids=report_ids, fields=fields
        )
        return {
            key: DiplomaExamReport.model_validate(value)
            for key, value in response.items()
            if value is not None
        }

    async def sign_exam_report(
        self,
        report_id: str,
    ) -> None:
        """
        Sign the report of a diploma exam in the name of the current user.

        USOS API: `theses/sign_report <https://apps.usos.pwr.edu.pl/developers/api/services/theses/#sign_report>`__, scopes: ``staff_perspective``, ``theses_protocols_write``.

        :param report_id: ID of the report.
        """
        await self.connection.post("services/theses/sign_report", report_id=report_id)
