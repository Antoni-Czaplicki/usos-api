from ..models import Page, Programme, ProgrammeMatch, ProgrammeStage, StudentProgramme
from .base import Fields, Service


class ProgrammeService(Service):
    """
    Programmes of study, and the programmes a student is enrolled in.
    """

    async def get_student_programmes(
        self,
        user_id: int | None = None,
        fields: list[str] | None = None,
        active_only: bool = True,
    ) -> list[StudentProgramme]:
        """
        Get the programmes of a student.

        USOS API: `progs/student <https://apps.usos.pwr.edu.pl/developers/api/services/progs/#student>`__.

        :param user_id: The ID of the student. If None, the currently authorized user is used.
        :param fields: The fields to include in the response. Whole list of fields can be found `here <https://apps.usos.pwr.edu.pl/developers/api/services/progs/#student_programme>`_.
        :param active_only: Whether to get only programmes with the status `active` or `graduated_before_diploma`.
        :return: The student programmes.
        """
        if fields is None:
            fields = [
                "id",
                "status",
                "admission_date",
                "is_primary",
                "stages",
                "programme[id|name|faculty[id|name]]",
            ]  # Default fields
        response = await self.connection.post(
            "services/progs/student",
            user_id=user_id,
            fields="|".join(fields),
            active_only="true" if active_only else "false",
        )
        return [StudentProgramme.model_validate(programme) for programme in response]

    async def get_programme(
        self,
        programme_id: str,
        fields: Fields = None,
    ) -> Programme:
        """
        Get a study programme.

        USOS API: `progs/programme <https://apps.usos.pwr.edu.pl/developers/api/services/progs/#programme>`__.

        :param programme_id: ID of a programme.
        :param fields: The fields you want to get.
        :return: The programme.
        """
        response = await self.connection.post(
            "services/progs/programme", programme_id=programme_id, fields=fields
        )
        return Programme.model_validate(response)

    async def get_programmes(
        self,
        programme_ids: list[str] | str,
        fields: Fields = None,
    ) -> dict[str, Programme]:
        """
        Get several study programmes.

        USOS API: `progs/programmes <https://apps.usos.pwr.edu.pl/developers/api/services/progs/#programmes>`__.

        :param programme_ids: The programme IDs.
        :param fields: The fields you want to get.
        :return: The programmes by ID; those that do not exist are left out.
        """
        response = await self.connection.post(
            "services/progs/programmes", programme_ids=programme_ids, fields=fields
        )
        return {
            key: Programme.model_validate(value)
            for key, value in response.items()
            if value is not None
        }

    async def search_programmes(
        self,
        lang: str,
        query: str | None = None,
        num: int | None = None,
        start: int | None = None,
        fields: Fields = None,
    ) -> Page[ProgrammeMatch]:
        """
        Search the study programmes by name.

        USOS API: `progs/search <https://apps.usos.pwr.edu.pl/developers/api/services/progs/#search>`__.

        :param lang: The language of the user, ``pl`` or ``en``.
        :param query: The text to search for.
        :param num: The number of results, usually at most 20.
        :param start: The index of the first result, 0 by default.
        :param fields: The fields you want to get.
        :return: The programme matches found, one page at a time.
        """
        response = await self.connection.post(
            "services/progs/search",
            lang=lang,
            query=query,
            num=num,
            start=start,
            fields=fields,
        )
        return Page[ProgrammeMatch].model_validate(response)

    async def add_to_search_history(
        self,
        programme_id: str,
    ) -> None:
        """
        Remember a study programme, so that searches of the current user show it first.

        USOS API: `progs/search_history_affect <https://apps.usos.pwr.edu.pl/developers/api/services/progs/#search_history_affect>`__.

        :param programme_id: ID of the programme.
        """
        await self.connection.post(
            "services/progs/search_history_affect", programme_id=programme_id
        )

    async def get_student_programme(
        self,
        student_programme_id: str,
        fields: Fields = None,
    ) -> StudentProgramme:
        """
        Get a student programme: the studies of one person on a study programme.

        USOS API: `progs/student_programme <https://apps.usos.pwr.edu.pl/developers/api/services/progs/#student_programme>`__.

        :param student_programme_id: ID of a student programme.
        :param fields: The fields you want to get.
        :return: The student programme.
        """
        response = await self.connection.post(
            "services/progs/student_programme",
            student_programme_id=student_programme_id,
            fields=fields,
        )
        return StudentProgramme.model_validate(response)

    async def get_student_programmes_by_ids(
        self,
        student_programme_ids: list[str],
        fields: Fields = None,
    ) -> dict[str, StudentProgramme]:
        """
        Get several student programmes.

        USOS API: `progs/student_programmes <https://apps.usos.pwr.edu.pl/developers/api/services/progs/#student_programmes>`__.

        :param student_programme_ids: The student programme IDs.
        :param fields: The fields you want to get.
        :return: The student programmes by ID; those that do not exist are left out.
        """
        response = await self.connection.post(
            "services/progs/student_programmes",
            student_programme_ids=student_programme_ids,
            fields=fields,
        )
        return {
            key: StudentProgramme.model_validate(value)
            for key, value in response.items()
            if value is not None
        }

    async def get_stage(
        self,
        stage_id: str,
        fields: Fields = None,
    ) -> ProgrammeStage:
        """
        Get a stage of a study programme.

        USOS API: `progs/stage <https://apps.usos.pwr.edu.pl/developers/api/services/progs/#stage>`__.

        :param stage_id: ID of a stage.
        :param fields: The fields you want to get.
        :return: The programme stage.
        """
        response = await self.connection.post(
            "services/progs/stage", id=stage_id, fields=fields
        )
        return ProgrammeStage.model_validate(response)

    async def get_used_credits(
        self,
        student_programme_id: int | None = None,
    ) -> float:
        """
        Get the sum of the ECTS credits that the current user has used.

        USOS API: `credits/used_sum <https://apps.usos.pwr.edu.pl/developers/api/services/credits/#used_sum>`__, scopes: ``studies``.

        :param student_programme_id: Only courses linked to this student programme.
        :return: The sum.
        """
        response: float = await self.connection.post(
            "services/credits/used_sum", students_programme_id=student_programme_id
        )
        return response
