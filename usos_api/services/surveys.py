from typing import Any

from ..models import Survey
from .base import Fields, Service


class SurveyService(Service):
    """
    Surveys about courses and lecturers.
    """

    async def get_surveys_to_fill(
        self,
        include_filled_out: bool | None = None,
        fields: Fields = None,
    ) -> list[Survey]:
        """
        Get the surveys that the current user can fill out.

        USOS API: `surveys/surveys_to_fill2 <https://apps.usos.pwr.edu.pl/developers/api/services/surveys/#surveys_to_fill2>`__, scopes: ``surveys_filling``.

        :param include_filled_out: Also surveys that the user has filled out.
        :param fields: The fields you want to get.
        :return: The surveys.
        """
        response = await self.connection.post(
            "services/surveys/surveys_to_fill2",
            include_filled_out=include_filled_out,
            fields=fields,
        )
        return [Survey.model_validate(item) for item in response]

    async def get_survey(
        self,
        survey_id: str,
        fields: Fields = None,
    ) -> Survey:
        """
        Get a survey.

        USOS API: `surveys/survey2 <https://apps.usos.pwr.edu.pl/developers/api/services/surveys/#survey2>`__.

        :param survey_id: ID of the survey.
        :param fields: The fields you want to get.
        :return: The survey.
        """
        response = await self.connection.post(
            "services/surveys/survey2", survey_id=survey_id, fields=fields
        )
        return Survey.model_validate(response)

    async def get_surveys(
        self,
        survey_ids: list[str],
        fields: Fields = None,
    ) -> dict[str, Survey]:
        """
        Get several surveys.

        USOS API: `surveys/surveys2 <https://apps.usos.pwr.edu.pl/developers/api/services/surveys/#surveys2>`__.

        :param survey_ids: IDs of the surveys.
        :param fields: The fields you want to get.
        :return: The surveys by ID; those that do not exist are left out.
        """
        response = await self.connection.post(
            "services/surveys/surveys2", survey_ids=survey_ids, fields=fields
        )
        return {
            key: Survey.model_validate(value)
            for key, value in response.items()
            if value is not None
        }

    async def fill_out_survey(
        self,
        survey_id: str,
        answers: dict[str, dict[str, Any]],
        comment: str | None = None,
    ) -> None:
        """
        Send the answers of the current user to a survey. They cannot be changed later.

        USOS API: `surveys/fill_out2 <https://apps.usos.pwr.edu.pl/developers/api/services/surveys/#fill_out2>`__, scopes: ``surveys_filling``.

        :param survey_id: ID of the survey.
        :param answers: The answers by the ID of the question: ``{"12": {"answers": ["34"], "comment": None}}``.
        :param comment: A comment to the whole survey, if the survey allows it.
        """
        await self.connection.post(
            "services/surveys/fill_out2",
            survey_id=survey_id,
            answers=answers,
            comment=comment,
        )

    async def get_surveys_about_me(
        self,
        term_ids: list[str] | None = None,
        fields: Fields = None,
    ) -> list[Survey]:
        """
        Get the surveys about the current user as a lecturer.

        USOS API: `surveys/surveys_about_me2 <https://apps.usos.pwr.edu.pl/developers/api/services/surveys/#surveys_about_me2>`__, scopes: ``surveys_reports``.

        :param term_ids: Only course surveys from these terms.
        :param fields: The fields you want to get.
        :return: The surveys.
        """
        response = await self.connection.post(
            "services/surveys/surveys_about_me2", term_ids=term_ids, fields=fields
        )
        return [Survey.model_validate(item) for item in response]
