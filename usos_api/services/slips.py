from datetime import datetime

from ..models import (
    Page,
    Slip,
    SlipItem,
    SlipQuestion,
    SlipTemplate,
    SlipTemplateMatch,
    SlipTrigger,
    SlipUserRoles,
    UserMatch,
)
from .base import Fields, Service


class SlipService(Service):
    """
    Electronic slips, for example the clearance slip at the end of studies. The whole module is in beta.
    """

    async def search_slips(
        self,
        lang: str,
        my_roles: list[str] | None = None,
        issued_by: list[str] | None = None,
        issued_for: list[str] | None = None,
        states: list[str] | None = None,
        template_ids: list[str] | None = None,
        faculty_ids: list[str] | None = None,
        programme_ids: list[str] | None = None,
        num: int | None = None,
        start: int | None = None,
        order_by: list[str] | None = None,
        fields: Fields = None,
    ) -> Page[Slip]:
        """
        Search the issued slips.

        USOS API: `slips/search_slips <https://apps.usos.pwr.edu.pl/developers/api/services/slips/#search_slips>`__, scopes: ``slips``.

        :param lang: The language of the results, ``pl`` or ``en``.
        :param my_roles: Only slips in which the current user has one of these roles: ``issuer``, ``answerer``, ``client`` or ``template_admin``.
        :param issued_by: Only slips issued by one of these users.
        :param issued_for: Only slips issued for one of these users.
        :param states: Only slips in one of these states: ``active`` or ``closed``.
        :param template_ids: Only slips made from one of these templates.
        :param faculty_ids: Only slips with templates of one of these faculties.
        :param programme_ids: Only slips for one of these study programmes.
        :param num: How many results to return, at most 100; 6 if left out.
        :param start: How many results to skip.
        :param order_by: The fields to sort by, with a dash in front for the opposite order; the newest first if left out.
        :param fields: The fields you want to get.
        :return: The slips that were found.
        """
        response = await self.connection.post(
            "services/slips/search_slips",
            langpref=lang,
            my_role=my_roles,
            issued_by=issued_by,
            issued_for=issued_for,
            state=states,
            tpl_ids=template_ids,
            fac_ids=faculty_ids,
            programme_ids=programme_ids,
            num=num,
            start=start,
            order_by=order_by,
            fields=fields,
        )
        return Page[Slip].model_validate(response)

    async def get_slip(
        self,
        slip_id: str,
        fields: Fields = None,
    ) -> Slip:
        """
        Get an issued slip.

        USOS API: `slips/slip <https://apps.usos.pwr.edu.pl/developers/api/services/slips/#slip>`__, scopes: ``slips``.

        :param slip_id: ID of the slip.
        :param fields: The fields you want to get.
        :return: The slip.
        """
        response = await self.connection.post(
            "services/slips/slip", slip_id=slip_id, fields=fields
        )
        return Slip.model_validate(response)

    async def get_slips(
        self,
        slip_ids: list[str],
        fields: Fields = None,
    ) -> dict[str, Slip]:
        """
        Get several issued slips.

        USOS API: `slips/slips <https://apps.usos.pwr.edu.pl/developers/api/services/slips/#slips>`__, scopes: ``slips``.

        :param slip_ids: IDs of the slips.
        :param fields: The fields you want to get.
        :return: The slips by ID; those that do not exist are left out.
        """
        response = await self.connection.post(
            "services/slips/slips", slip_ids=slip_ids, fields=fields
        )
        return {
            key: Slip.model_validate(value)
            for key, value in response.items()
            if value is not None
        }

    async def get_slip_item(
        self,
        item_id: str,
        fields: Fields = None,
    ) -> SlipItem:
        """
        Get a question on an issued slip with its answer.

        USOS API: `slips/slipquestion <https://apps.usos.pwr.edu.pl/developers/api/services/slips/#slipquestion>`__, scopes: ``slips``.

        :param item_id: ID of the question on the slip.
        :param fields: The fields you want to get.
        :return: The question on the slip.
        """
        response = await self.connection.post(
            "services/slips/slipquestion", sq_id=item_id, fields=fields
        )
        return SlipItem.model_validate(response)

    async def get_slip_items(
        self,
        item_ids: list[str],
        fields: Fields = None,
    ) -> dict[str, SlipItem]:
        """
        Get several questions on issued slips with their answers.

        USOS API: `slips/slipquestions <https://apps.usos.pwr.edu.pl/developers/api/services/slips/#slipquestions>`__, scopes: ``slips``.

        :param item_ids: IDs of the questions on slips.
        :param fields: The fields you want to get.
        :return: The questions on slips by ID; those that do not exist are left out.
        """
        response = await self.connection.post(
            "services/slips/slipquestions", sq_ids=item_ids, fields=fields
        )
        return {
            key: SlipItem.model_validate(value)
            for key, value in response.items()
            if value is not None
        }

    async def get_items_to_answer(
        self,
        lang: str,
        unanswered_before: datetime | None = None,
        answer_filter: str | None = None,
        num: int | None = None,
        start: int | None = None,
        order_by: list[str] | None = None,
        fields: Fields = None,
    ) -> Page[SlipItem]:
        """
        Get the questions on slips that the current user can answer.

        USOS API: `slips/to_be_answered <https://apps.usos.pwr.edu.pl/developers/api/services/slips/#to_be_answered>`__, scopes: ``slips``.

        :param lang: The language of the results, ``pl`` or ``en``.
        :param unanswered_before: Also questions answered after this moment.
        :param answer_filter: With ``unanswered_before``: only answers that start with this text.
        :param num: How many results to return, at most 100; 6 if left out.
        :param start: How many results to skip.
        :param order_by: The fields to sort by, with a dash in front for the opposite order.
        :param fields: The fields you want to get.
        :return: The questions on slips.
        """
        response = await self.connection.post(
            "services/slips/to_be_answered",
            langpref=lang,
            unanswered_before=unanswered_before,
            answer_filter=answer_filter,
            num=num,
            start=start,
            order_by=order_by,
            fields=fields,
        )
        return Page[SlipItem].model_validate(response)

    async def get_user_roles(
        self,
    ) -> SlipUserRoles:
        """
        Get the roles of the current user in this module.

        USOS API: `slips/user_roles <https://apps.usos.pwr.edu.pl/developers/api/services/slips/#user_roles>`__.

        :return: The roles.
        """
        response = await self.connection.post("services/slips/user_roles")
        return SlipUserRoles.model_validate(response)

    async def search_answerers(
        self,
        lang: str,
        query: str | None = None,
        num: int | None = None,
        start: int | None = None,
        fields: Fields = None,
    ) -> Page[UserMatch]:
        """
        Search the users who can answer questions on slips.

        USOS API: `slips/search_answerer <https://apps.usos.pwr.edu.pl/developers/api/services/slips/#search_answerer>`__, scopes: ``slips``.

        :param lang: The language of the results, ``pl`` or ``en``.
        :param query: The name of a user.
        :param num: How many results to return, at most 20; 6 if left out.
        :param start: How many results to skip.
        :param fields: The fields you want to get.
        :return: The users that were found.
        """
        response = await self.connection.post(
            "services/slips/search_answerer",
            lang=lang,
            query=query,
            num=num,
            start=start,
            fields=fields,
        )
        return Page[UserMatch].model_validate(response)

    async def search_issuers(
        self,
        lang: str,
        query: str | None = None,
        num: int | None = None,
        start: int | None = None,
        fields: Fields = None,
    ) -> Page[UserMatch]:
        """
        Search the users who can issue slips.

        USOS API: `slips/search_issuer <https://apps.usos.pwr.edu.pl/developers/api/services/slips/#search_issuer>`__, scopes: ``slips``.

        :param lang: The language of the results, ``pl`` or ``en``.
        :param query: The name of a user.
        :param num: How many results to return, at most 20; 6 if left out.
        :param start: How many results to skip.
        :param fields: The fields you want to get.
        :return: The users that were found.
        """
        response = await self.connection.post(
            "services/slips/search_issuer",
            lang=lang,
            query=query,
            num=num,
            start=start,
            fields=fields,
        )
        return Page[UserMatch].model_validate(response)

    async def search_templates(
        self,
        lang: str,
        query: str | None = None,
        issuable_only: bool | None = None,
        editable_only: bool | None = None,
        faculty_ids: list[str] | None = None,
        num: int | None = None,
        start: int | None = None,
        order_by: list[str] | None = None,
        fields: Fields = None,
    ) -> Page[SlipTemplateMatch]:
        """
        Search the templates of slips.

        USOS API: `slips/search_templates <https://apps.usos.pwr.edu.pl/developers/api/services/slips/#search_templates>`__.

        :param lang: The language of the results, ``pl`` or ``en``.
        :param query: A part of the name of the template or its ID.
        :param issuable_only: Only templates from which the current user can issue slips.
        :param editable_only: Only templates that the current user can change.
        :param faculty_ids: Only templates of one of these faculties.
        :param num: How many results to return, at most 100; 6 if left out.
        :param start: How many results to skip.
        :param order_by: The fields to sort by, with a dash in front for the opposite order.
        :param fields: The fields you want to get.
        :return: The templates that were found.
        """
        response = await self.connection.post(
            "services/slips/search_templates",
            langpref=lang,
            query=query,
            issuable_only=issuable_only,
            editable_only=editable_only,
            fac_ids=faculty_ids,
            num=num,
            start=start,
            order_by=order_by,
            fields=fields,
        )
        return Page[SlipTemplateMatch].model_validate(response)

    async def get_template(
        self,
        template_id: str,
        fields: Fields = None,
    ) -> SlipTemplate:
        """
        Get a template of slips.

        USOS API: `slips/template <https://apps.usos.pwr.edu.pl/developers/api/services/slips/#template>`__.

        :param template_id: ID of the template.
        :param fields: The fields you want to get.
        :return: The template.
        """
        response = await self.connection.post(
            "services/slips/template", tpl_id=template_id, fields=fields
        )
        return SlipTemplate.model_validate(response)

    async def get_templates(
        self,
        template_ids: list[str],
        fields: Fields = None,
    ) -> dict[str, SlipTemplate]:
        """
        Get several templates of slips.

        USOS API: `slips/templates <https://apps.usos.pwr.edu.pl/developers/api/services/slips/#templates>`__.

        :param template_ids: IDs of the templates.
        :param fields: The fields you want to get.
        :return: The templates by ID; those that do not exist are left out.
        """
        response = await self.connection.post(
            "services/slips/templates", tpl_ids=template_ids, fields=fields
        )
        return {
            key: SlipTemplate.model_validate(value)
            for key, value in response.items()
            if value is not None
        }

    async def get_question(
        self,
        question_id: str,
        fields: Fields = None,
    ) -> SlipQuestion:
        """
        Get a question of a template.

        USOS API: `slips/question <https://apps.usos.pwr.edu.pl/developers/api/services/slips/#question>`__.

        :param question_id: ID of the question.
        :param fields: The fields you want to get.
        :return: The question.
        """
        response = await self.connection.post(
            "services/slips/question", question_id=question_id, fields=fields
        )
        return SlipQuestion.model_validate(response)

    async def get_questions(
        self,
        question_ids: list[str],
        fields: Fields = None,
    ) -> dict[str, SlipQuestion]:
        """
        Get several questions of templates.

        USOS API: `slips/questions <https://apps.usos.pwr.edu.pl/developers/api/services/slips/#questions>`__.

        :param question_ids: IDs of the questions.
        :param fields: The fields you want to get.
        :return: The questions by ID; those that do not exist are left out.
        """
        response = await self.connection.post(
            "services/slips/questions", question_ids=question_ids, fields=fields
        )
        return {
            key: SlipQuestion.model_validate(value)
            for key, value in response.items()
            if value is not None
        }

    async def get_triggers_index(
        self,
        fields: Fields = None,
    ) -> list[SlipTrigger]:
        """
        Get all automatic actions that questions can have.

        USOS API: `slips/trigger_index <https://apps.usos.pwr.edu.pl/developers/api/services/slips/#trigger_index>`__.

        :param fields: The fields you want to get.
        :return: The triggers.
        """
        response = await self.connection.post(
            "services/slips/trigger_index", fields=fields
        )
        return [SlipTrigger.model_validate(item) for item in response]

    async def get_trigger(
        self,
        trigger_id: str,
        fields: Fields = None,
    ) -> SlipTrigger:
        """
        Get an automatic action that questions can have.

        USOS API: `slips/trigger <https://apps.usos.pwr.edu.pl/developers/api/services/slips/#trigger>`__.

        :param trigger_id: ID of the trigger.
        :param fields: The fields you want to get.
        :return: The trigger.
        """
        response = await self.connection.post(
            "services/slips/trigger", trigger_id=trigger_id, fields=fields
        )
        return SlipTrigger.model_validate(response)

    async def get_triggers(
        self,
        trigger_ids: list[str],
        fields: Fields = None,
    ) -> dict[str, SlipTrigger]:
        """
        Get several automatic actions that questions can have.

        USOS API: `slips/triggers <https://apps.usos.pwr.edu.pl/developers/api/services/slips/#triggers>`__.

        :param trigger_ids: IDs of the triggers.
        :param fields: The fields you want to get.
        :return: The triggers by ID; those that do not exist are left out.
        """
        response = await self.connection.post(
            "services/slips/triggers", trigger_ids=trigger_ids, fields=fields
        )
        return {
            key: SlipTrigger.model_validate(value)
            for key, value in response.items()
            if value is not None
        }

    async def issue_slip(
        self,
        template_id: str,
        client_user_id: str,
        student_programme_id: str | None = None,
    ) -> str:
        """
        Issue a slip.

        USOS API: `slips/issue_slip <https://apps.usos.pwr.edu.pl/developers/api/services/slips/#issue_slip>`__, scopes: ``slips``.

        :param template_id: ID of the template.
        :param client_user_id: ID of the user who gets the slip.
        :param student_programme_id: ID of the student programme.
        :return: ID of the slip.
        """
        response = await self.connection.post(
            "services/slips/issue_slip",
            tpl_id=template_id,
            client_user_id=client_user_id,
            student_programme_id=student_programme_id,
        )
        return str(response["slip_id"])

    async def update_slip(
        self,
        slip_id: str,
        state: str | None = None,
        student_programme_id: str | None = None,
        issuers_comment: str | None = None,
        question_ids: list[str] | None = None,
    ) -> None:
        """
        Change an issued slip. What is left out stays as it is.

        USOS API: `slips/update_slip <https://apps.usos.pwr.edu.pl/developers/api/services/slips/#update_slip>`__, scopes: ``slips``.

        :param slip_id: ID of the slip.
        :param state: ``active`` or ``closed``.
        :param student_programme_id: ID of the student programme; an empty text removes it.
        :param issuers_comment: The comment of the issuers.
        :param question_ids: IDs of all questions that should be on the slip.
        """
        await self.connection.post(
            "services/slips/update_slip",
            slip_id=slip_id,
            state=state,
            student_programme_id=student_programme_id,
            issuers_comment=issuers_comment,
            question_ids=question_ids,
        )

    async def update_slip_item(
        self,
        item_id: str,
        answer: str | None = None,
        extra_answerers: list[str] | None = None,
    ) -> None:
        """
        Answer a question on an issued slip or choose who can answer it. What is left out stays as it is.

        USOS API: `slips/update_slipquestion <https://apps.usos.pwr.edu.pl/developers/api/services/slips/#update_slipquestion>`__, scopes: ``slips``.

        :param item_id: ID of the question on the slip.
        :param answer: The answer; an empty text removes it.
        :param extra_answerers: IDs of all additional users who can answer.
        """
        await self.connection.post(
            "services/slips/update_slipquestion",
            sq_id=item_id,
            answer=answer,
            extra_answerers=extra_answerers,
        )

    async def delete_slip(
        self,
        slip_id: str,
    ) -> None:
        """
        Delete an issued slip.

        USOS API: `slips/delete_slip <https://apps.usos.pwr.edu.pl/developers/api/services/slips/#delete_slip>`__, scopes: ``slips``.

        :param slip_id: ID of the slip.
        """
        await self.connection.post("services/slips/delete_slip", slip_id=slip_id)

    async def create_template(
        self,
        faculty_id: str,
        name: str,
        lang: str | None = None,
    ) -> str:
        """
        Make a template of slips.

        USOS API: `slips/create_template <https://apps.usos.pwr.edu.pl/developers/api/services/slips/#create_template>`__, scopes: ``slips_admin``.

        :param faculty_id: ID of the faculty.
        :param name: The name, at most 75 characters.
        :param lang: The language of the template, ``pl`` or ``en``; Polish if left out.
        :return: ID of the template.
        """
        response = await self.connection.post(
            "services/slips/create_template", fac_id=faculty_id, name=name, lang=lang
        )
        return str(response["tpl_id"])

    async def update_template(
        self,
        template_id: str,
        faculty_id: str | None = None,
        name: str | None = None,
        lang: str | None = None,
        state: str | None = None,
        description_for_issuers: str | None = None,
        questions_order: list[str] | None = None,
        connected_template_ids: list[str] | None = None,
    ) -> None:
        """
        Change a template of slips. What is left out stays as it is.

        USOS API: `slips/update_template <https://apps.usos.pwr.edu.pl/developers/api/services/slips/#update_template>`__, scopes: ``slips_admin``.

        :param template_id: ID of the template.
        :param faculty_id: ID of the faculty.
        :param name: The name, at most 75 characters.
        :param lang: The language of the template, ``pl`` or ``en``.
        :param state: ``draft``, ``active`` or ``obsolete``. A template cannot become a draft again.
        :param description_for_issuers: A note for those who issue slips.
        :param questions_order: IDs of the questions in their new order.
        :param connected_template_ids: IDs of all templates that are issued together with this one; an empty text removes them.
        """
        await self.connection.post(
            "services/slips/update_template",
            tpl_id=template_id,
            fac_id=faculty_id,
            name=name,
            lang=lang,
            state=state,
            desc_for_issuers=description_for_issuers,
            questions_order=questions_order,
            connected_tpl_ids=connected_template_ids,
        )

    async def delete_template(
        self,
        template_id: str,
    ) -> None:
        """
        Delete a template of slips.

        USOS API: `slips/delete_template <https://apps.usos.pwr.edu.pl/developers/api/services/slips/#delete_template>`__, scopes: ``slips_admin``.

        :param template_id: ID of the template.
        """
        await self.connection.post("services/slips/delete_template", tpl_id=template_id)

    async def add_question(
        self,
        template_id: str,
        question: str,
    ) -> str:
        """
        Add a question to a template.

        USOS API: `slips/add_question <https://apps.usos.pwr.edu.pl/developers/api/services/slips/#add_question>`__, scopes: ``slips_admin``.

        :param template_id: ID of the template.
        :param question: The question, at most 100 characters, with a question mark at the end.
        :return: ID of the question.
        """
        response = await self.connection.post(
            "services/slips/add_question", tpl_id=template_id, question=question
        )
        return str(response["question_id"])

    async def update_question(
        self,
        question_id: str,
        question: str | None = None,
        description_for_answerers: str | None = None,
        is_meaning_changed: bool | None = None,
        answerers: list[str] | None = None,
        is_included_by_default: bool | None = None,
        can_client_answer: bool | None = None,
        can_issuers_answer: bool | None = None,
        can_issuers_assign_answerers: bool | None = None,
        is_obsolete: bool | None = None,
        regexp_cleared: str | None = None,
        regexp_rejected: str | None = None,
        quick_answers: list[str] | None = None,
        trigger_ids: list[str] | None = None,
    ) -> str | None:
        """
        Change a question of a template. What is left out stays as it is.

        USOS API: `slips/update_question <https://apps.usos.pwr.edu.pl/developers/api/services/slips/#update_question>`__, scopes: ``slips_admin``.

        :param question_id: ID of the question.
        :param question: The question, at most 100 characters, with a question mark at the end.
        :param description_for_answerers: A note for those who answer.
        :param is_meaning_changed: False if the answers that were already given stay right; true if left out. Then the API may make a new question.
        :param answerers: IDs of all users who can answer.
        :param is_included_by_default: Put the question on new slips by default.
        :param can_client_answer: Let the user of the slip answer.
        :param can_issuers_answer: Let the issuers answer.
        :param can_issuers_assign_answerers: Let the issuers choose more users who can answer.
        :param is_obsolete: Do not use the question on new slips.
        :param regexp_cleared: The regular expression of positive answers.
        :param regexp_rejected: The regular expression of negative answers.
        :param quick_answers: Common answers to choose from.
        :param trigger_ids: IDs of all automatic actions of the question.
        :return: ID of the new question if the API had to make one, otherwise None.
        """
        response = await self.connection.post(
            "services/slips/update_question",
            question_id=question_id,
            question=question,
            desc_for_answerers=description_for_answerers,
            is_meaning_changed=is_meaning_changed,
            answerers=answerers,
            is_included_by_default=is_included_by_default,
            can_client_answer=can_client_answer,
            can_issuers_answer=can_issuers_answer,
            can_issuers_assign_answerers=can_issuers_assign_answerers,
            is_obsolete=is_obsolete,
            regexp_cleared=regexp_cleared,
            regexp_rejected=regexp_rejected,
            quick_answers=quick_answers,
            trigger_ids=trigger_ids,
        )
        new_id = response.get("question_id")
        return None if new_id is None else str(new_id)

    async def delete_question(
        self,
        question_id: str,
    ) -> None:
        """
        Delete a question from a template.

        USOS API: `slips/delete_question <https://apps.usos.pwr.edu.pl/developers/api/services/slips/#delete_question>`__, scopes: ``slips_admin``.

        :param question_id: ID of the question.
        """
        await self.connection.post(
            "services/slips/delete_question", question_id=question_id
        )
