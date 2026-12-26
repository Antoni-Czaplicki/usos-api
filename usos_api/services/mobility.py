from datetime import date

from ..models import (
    ExternalCourse,
    ExternalCourseUnit,
    LearningAgreement,
    LearningAgreementApproval,
    LearningAgreementComponent,
    LearningAgreementVersion,
    Mobility,
    MobilityChangeReason,
    MobilityCourseMatch,
    MobilityDecision,
    MobilityDecisionCourse,
    MobilityDecisionPoints,
    MobilityExternalUser,
    MobilityInstitution,
    MobilityLanguage,
    MobilityPointsType,
    Page,
)
from .base import Fields, Service


class MobilityService(Service):
    """
    Studies at other universities: exchanges, learning agreements and the decisions about what is recognised afterwards.
    """

    async def get_student_mobilities(
        self,
        fields: Fields = None,
    ) -> list[Mobility]:
        """
        Get the exchanges of the current user as a student.

        USOS API: `mobility/student <https://apps.usos.pwr.edu.pl/developers/api/services/mobility/#student>`__.

        :param fields: The fields you want to get.
        :return: The exchanges.
        """
        response = await self.connection.post(
            "services/mobility/student", fields=fields
        )
        return [Mobility.model_validate(item) for item in response]

    async def get_coordinator_mobilities(
        self,
        la_status: str | None = None,
        latest_version_status: str | None = None,
        faculty_id: str | None = None,
        country_name: str | None = None,
        receiving_institution_name: str | None = None,
        term_id: str | None = None,
        isced: str | None = None,
        user_id: str | None = None,
        supervisor_id: str | None = None,
        organizational_supervisor_id: str | None = None,
        order_by: str | None = None,
        fields: Fields = None,
    ) -> list[Mobility]:
        """
        Get the exchanges that the current user looks after as a coordinator.

        USOS API: `mobility/coordinator <https://apps.usos.pwr.edu.pl/developers/api/services/mobility/#coordinator>`__.

        :param la_status: Only exchanges whose learning agreement has this status.
        :param latest_version_status: Only exchanges whose latest version of the learning agreement has this status.
        :param faculty_id: Only exchanges of this faculty.
        :param country_name: Only exchanges to this country.
        :param receiving_institution_name: Only exchanges to this institution.
        :param term_id: Only exchanges in this term.
        :param isced: Only exchanges with this Erasmus code.
        :param user_id: Only exchanges of this student.
        :param supervisor_id: Only exchanges with this supervisor.
        :param organizational_supervisor_id: Only exchanges with this organisational supervisor.
        :param order_by: The field to sort by; the ID if left out.
        :param fields: The fields you want to get.
        :return: The exchanges.
        """
        response = await self.connection.post(
            "services/mobility/coordinator",
            la_status=la_status,
            latest_version_status=latest_version_status,
            faculty_id=faculty_id,
            country_name=country_name,
            receiving_institution_name=receiving_institution_name,
            term_id=term_id,
            isced=isced,
            user_id=user_id,
            supervisor_id=supervisor_id,
            organizational_supervisor_id=organizational_supervisor_id,
            order_by=order_by,
            fields=fields,
        )
        return [Mobility.model_validate(item) for item in response]

    async def get_mobility(
        self,
        mobility_id: str,
        fields: Fields = None,
    ) -> Mobility:
        """
        Get an exchange.

        USOS API: `mobility/mobility <https://apps.usos.pwr.edu.pl/developers/api/services/mobility/#mobility>`__.

        :param mobility_id: ID of the mobility.
        :param fields: The fields you want to get.
        :return: The exchange.
        """
        response = await self.connection.post(
            "services/mobility/mobility", id=mobility_id, fields=fields
        )
        return Mobility.model_validate(response)

    async def get_learning_agreement(
        self,
        agreement_id: str,
        fields: Fields = None,
    ) -> LearningAgreement:
        """
        Get a learning agreement.

        USOS API: `mobility/la <https://apps.usos.pwr.edu.pl/developers/api/services/mobility/#la>`__.

        :param agreement_id: ID of the learning agreement.
        :param fields: The fields you want to get.
        :return: The learning agreement.
        """
        response = await self.connection.post(
            "services/mobility/la", id=agreement_id, fields=fields
        )
        return LearningAgreement.model_validate(response)

    async def get_version(
        self,
        version_id: str,
        fields: Fields = None,
    ) -> LearningAgreementVersion:
        """
        Get a version of a learning agreement.

        USOS API: `mobility/la_version <https://apps.usos.pwr.edu.pl/developers/api/services/mobility/#la_version>`__.

        :param version_id: ID of the version.
        :param fields: The fields you want to get.
        :return: The version.
        """
        response = await self.connection.post(
            "services/mobility/la_version", id=version_id, fields=fields
        )
        return LearningAgreementVersion.model_validate(response)

    async def get_component(
        self,
        component_id: str,
        fields: Fields = None,
    ) -> LearningAgreementComponent:
        """
        Get one entry of a learning agreement.

        USOS API: `mobility/component <https://apps.usos.pwr.edu.pl/developers/api/services/mobility/#component>`__.

        :param component_id: ID of the component.
        :param fields: The fields you want to get.
        :return: The entry.
        """
        response = await self.connection.post(
            "services/mobility/component", id=component_id, fields=fields
        )
        return LearningAgreementComponent.model_validate(response)

    async def get_approval(
        self,
        approval_id: str,
        fields: Fields = None,
    ) -> LearningAgreementApproval:
        """
        Get an approval of a version of a learning agreement.

        USOS API: `mobility/approval <https://apps.usos.pwr.edu.pl/developers/api/services/mobility/#approval>`__.

        :param approval_id: ID of the approval.
        :param fields: The fields you want to get.
        :return: The approval.
        """
        response = await self.connection.post(
            "services/mobility/approval", id=approval_id, fields=fields
        )
        return LearningAgreementApproval.model_validate(response)

    async def get_agreement_pdf(
        self,
        mobility_id: str,
    ) -> bytes:
        """
        Get the learning agreement of an exchange as a PDF file.

        USOS API: `mobility/fetch_pdf <https://apps.usos.pwr.edu.pl/developers/api/services/mobility/#fetch_pdf>`__.

        :param mobility_id: ID of the mobility.
        :return: The content of the file.
        """
        return await self.connection.download(
            "services/mobility/fetch_pdf", mobility_id=mobility_id
        )

    async def get_decision(
        self,
        decision_id: str,
        fields: Fields = None,
    ) -> MobilityDecision:
        """
        Get a decision about what is recognised.

        USOS API: `mobility/decision <https://apps.usos.pwr.edu.pl/developers/api/services/mobility/#decision>`__.

        :param decision_id: ID of the decision.
        :param fields: The fields you want to get.
        :return: The decision.
        """
        response = await self.connection.post(
            "services/mobility/decision", id=decision_id, fields=fields
        )
        return MobilityDecision.model_validate(response)

    async def get_decision_points(
        self,
        points_id: str,
        decision_id: str,
        fields: Fields = None,
    ) -> MobilityDecisionPoints:
        """
        Get points that a decision recognises.

        USOS API: `mobility/decision_points <https://apps.usos.pwr.edu.pl/developers/api/services/mobility/#decision_points>`__.

        :param points_id: ID of the points.
        :param decision_id: ID of the decision.
        :param fields: The fields you want to get.
        :return: The points.
        """
        response = await self.connection.post(
            "services/mobility/decision_points",
            id=points_id,
            decision_id=decision_id,
            fields=fields,
        )
        return MobilityDecisionPoints.model_validate(response)

    async def get_decision_course(
        self,
        course_id: str,
        decision_id: str,
        fields: Fields = None,
    ) -> MobilityDecisionCourse:
        """
        Get a course that a decision recognises.

        USOS API: `mobility/decisions_course <https://apps.usos.pwr.edu.pl/developers/api/services/mobility/#decisions_course>`__.

        :param course_id: ID of the course within the decision.
        :param decision_id: ID of the decision.
        :param fields: The fields you want to get.
        :return: The course.
        """
        response = await self.connection.post(
            "services/mobility/decisions_course",
            id=course_id,
            decision_id=decision_id,
            fields=fields,
        )
        return MobilityDecisionCourse.model_validate(response)

    async def get_external_course(
        self,
        external_course_id: str,
        decision_id: str,
        fields: Fields = None,
    ) -> ExternalCourse:
        """
        Get a course that a student took abroad.

        USOS API: `mobility/external_course <https://apps.usos.pwr.edu.pl/developers/api/services/mobility/#external_course>`__.

        :param external_course_id: ID of the external course.
        :param decision_id: ID of the decision.
        :param fields: The fields you want to get.
        :return: The course.
        """
        response = await self.connection.post(
            "services/mobility/external_course",
            id=external_course_id,
            decision_id=decision_id,
            fields=fields,
        )
        return ExternalCourse.model_validate(response)

    async def get_external_course_unit(
        self,
        external_course_id: str,
        decision_id: str,
        class_type_id: str,
        fields: Fields = None,
    ) -> ExternalCourseUnit:
        """
        Get the classes of one type in a course abroad.

        USOS API: `mobility/external_course_unit <https://apps.usos.pwr.edu.pl/developers/api/services/mobility/#external_course_unit>`__.

        :param external_course_id: ID of the external course.
        :param decision_id: ID of the decision.
        :param class_type_id: ID of the class type.
        :param fields: The fields you want to get.
        :return: The course unit.
        """
        response = await self.connection.post(
            "services/mobility/external_course_unit",
            external_course_id=external_course_id,
            decision_id=decision_id,
            classtype_id=class_type_id,
            fields=fields,
        )
        return ExternalCourseUnit.model_validate(response)

    async def get_external_user(
        self,
        external_user_id: str,
        fields: Fields = None,
    ) -> MobilityExternalUser:
        """
        Get a person from another institution.

        USOS API: `mobility/external_user <https://apps.usos.pwr.edu.pl/developers/api/services/mobility/#external_user>`__.

        :param external_user_id: ID of the external user.
        :param fields: The fields you want to get.
        :return: The person.
        """
        response = await self.connection.post(
            "services/mobility/external_user", id=external_user_id, fields=fields
        )
        return MobilityExternalUser.model_validate(response)

    async def get_institution(
        self,
        institution_id: str,
        fields: Fields = None,
    ) -> MobilityInstitution:
        """
        Get an institution that takes part in exchanges.

        USOS API: `mobility/institution <https://apps.usos.pwr.edu.pl/developers/api/services/mobility/#institution>`__.

        :param institution_id: ID of the institution.
        :param fields: The fields you want to get.
        :return: The institution.
        """
        response = await self.connection.post(
            "services/mobility/institution", id=institution_id, fields=fields
        )
        return MobilityInstitution.model_validate(response)

    async def get_languages_index(
        self,
        fields: Fields = None,
    ) -> list[MobilityLanguage]:
        """
        Get all languages of courses.

        USOS API: `mobility/languages_index <https://apps.usos.pwr.edu.pl/developers/api/services/mobility/#languages_index>`__.

        :param fields: The fields you want to get.
        :return: The languages.
        """
        response = await self.connection.post(
            "services/mobility/languages_index", fields=fields
        )
        return [MobilityLanguage.model_validate(item) for item in response]

    async def get_language(
        self,
        language_id: str,
        fields: Fields = None,
    ) -> MobilityLanguage:
        """
        Get a language of courses.

        USOS API: `mobility/language <https://apps.usos.pwr.edu.pl/developers/api/services/mobility/#language>`__.

        :param language_id: ID of the language.
        :param fields: The fields you want to get.
        :return: The language.
        """
        response = await self.connection.post(
            "services/mobility/language", id=language_id, fields=fields
        )
        return MobilityLanguage.model_validate(response)

    async def get_points_types_index(
        self,
        fields: Fields = None,
    ) -> list[MobilityPointsType]:
        """
        Get all types of points.

        USOS API: `mobility/points_type_index <https://apps.usos.pwr.edu.pl/developers/api/services/mobility/#points_type_index>`__.

        :param fields: The fields you want to get.
        :return: The types of points.
        """
        response = await self.connection.post(
            "services/mobility/points_type_index", fields=fields
        )
        return [MobilityPointsType.model_validate(item) for item in response]

    async def get_points_type(
        self,
        points_type_id: str,
        fields: Fields = None,
    ) -> MobilityPointsType:
        """
        Get a type of points.

        USOS API: `mobility/points_type <https://apps.usos.pwr.edu.pl/developers/api/services/mobility/#points_type>`__.

        :param points_type_id: ID of the points type.
        :param fields: The fields you want to get.
        :return: The type of points.
        """
        response = await self.connection.post(
            "services/mobility/points_type", id=points_type_id, fields=fields
        )
        return MobilityPointsType.model_validate(response)

    async def get_change_reasons(
        self,
        change_type: str,
        fields: Fields = None,
    ) -> list[MobilityChangeReason]:
        """
        Get the reasons for a change that can be chosen.

        USOS API: `mobility/change_reasons <https://apps.usos.pwr.edu.pl/developers/api/services/mobility/#change_reasons>`__.

        :param change_type: ``updated`` or ``deleted``.
        :param fields: The fields you want to get.
        :return: The reasons.
        """
        response = await self.connection.post(
            "services/mobility/change_reasons", type=change_type, fields=fields
        )
        return [MobilityChangeReason.model_validate(item) for item in response]

    async def get_change_reason(
        self,
        reason_id: str,
        fields: Fields = None,
    ) -> MobilityChangeReason:
        """
        Get a reason for a change.

        USOS API: `mobility/change_reason <https://apps.usos.pwr.edu.pl/developers/api/services/mobility/#change_reason>`__.

        :param reason_id: ID of the reason.
        :param fields: The fields you want to get.
        :return: The reason.
        """
        response = await self.connection.post(
            "services/mobility/change_reason", id=reason_id, fields=fields
        )
        return MobilityChangeReason.model_validate(response)

    async def search_courses(
        self,
        query: str,
        lang: str,
        num: int,
        mobility_id: str,
    ) -> Page[MobilityCourseMatch]:
        """
        Search the courses of the own university for a learning agreement.

        USOS API: `mobility/search_course <https://apps.usos.pwr.edu.pl/developers/api/services/mobility/#search_course>`__.

        :param query: The name or the code of a course.
        :param lang: The language of the name, ``pl`` or ``en``.
        :param num: How many results to return.
        :param mobility_id: ID of the exchange, for which the ECTS credits are counted.
        :return: The courses that were found.
        """
        response = await self.connection.post(
            "services/mobility/search_course",
            query=query,
            lang=lang,
            num=num,
            mobility_id=mobility_id,
        )
        return Page[MobilityCourseMatch].model_validate(response)

    async def update_mobility(
        self,
        mobility_id: str,
        start_date: date | None = None,
        end_date: date | None = None,
        contact_person_id: str | None = None,
        fields: Fields = None,
    ) -> Mobility:
        """
        Change an exchange. What is left out stays as it is.

        USOS API: `mobility/update_mobility <https://apps.usos.pwr.edu.pl/developers/api/services/mobility/#update_mobility>`__.

        :param mobility_id: ID of the mobility.
        :param start_date: The first day.
        :param end_date: The last day.
        :param contact_person_id: ID of the contact person at the other institution.
        :param fields: The fields you want to get.
        :return: The exchange.
        """
        response = await self.connection.post(
            "services/mobility/update_mobility",
            id=mobility_id,
            start_date=start_date,
            end_date=end_date,
            contact_person_id=contact_person_id,
            fields=fields,
        )
        return Mobility.model_validate(response)

    async def create_learning_agreement(
        self,
        mobility_id: str,
        mobility_type: str,
        eqf_level: str,
    ) -> str:
        """
        Make a learning agreement for an exchange.

        USOS API: `mobility/create_la <https://apps.usos.pwr.edu.pl/developers/api/services/mobility/#create_la>`__.

        :param mobility_id: ID of the mobility.
        :param mobility_type: ``semester``, ``blended`` or ``doctoral``.
        :param eqf_level: The level of the studies in the European Qualifications Framework.
        :return: ID of the learning agreement.
        """
        response = await self.connection.post(
            "services/mobility/create_la",
            mobility_id=mobility_id,
            mobility_type=mobility_type,
            eqf_level=eqf_level,
        )
        return str(response)

    async def update_learning_agreement(
        self,
        agreement_id: str,
        eqf_level: str | None = None,
        learning_outcomes_url: str | None = None,
        provisions_url: str | None = None,
    ) -> None:
        """
        Change a learning agreement. What is left out stays as it is.

        USOS API: `mobility/update_la <https://apps.usos.pwr.edu.pl/developers/api/services/mobility/#update_la>`__.

        :param agreement_id: ID of the learning agreement.
        :param eqf_level: The level of the studies in the European Qualifications Framework.
        :param learning_outcomes_url: The address of a page with the learning outcomes.
        :param provisions_url: The address of a page with the rules for courses that were not passed.
        """
        await self.connection.post(
            "services/mobility/update_la",
            la_id=agreement_id,
            eqf_level=eqf_level,
            learning_outcomes_url=learning_outcomes_url,
            provisions_url=provisions_url,
        )

    async def update_learning_agreement_status(
        self,
        agreement_id: str,
        status: str,
    ) -> None:
        """
        Change the status of a learning agreement.

        USOS API: `mobility/update_la_status <https://apps.usos.pwr.edu.pl/developers/api/services/mobility/#update_la_status>`__.

        :param agreement_id: ID of the learning agreement.
        :param status: ``editable``, ``decision_editable``, ``coordinator_approved`` or ``approved``.
        """
        await self.connection.post(
            "services/mobility/update_la_status", la_id=agreement_id, status=status
        )

    async def delete_learning_agreement(
        self,
        agreement_id: str,
    ) -> None:
        """
        Delete a learning agreement.

        USOS API: `mobility/delete_la <https://apps.usos.pwr.edu.pl/developers/api/services/mobility/#delete_la>`__.

        :param agreement_id: ID of the learning agreement.
        """
        await self.connection.post("services/mobility/delete_la", la_id=agreement_id)

    async def send_change_notification(
        self,
        agreement_id: str,
    ) -> None:
        """
        Tell the other university again that a learning agreement has changed (CNR, change notification request).

        USOS API: `mobility/create_cnr <https://apps.usos.pwr.edu.pl/developers/api/services/mobility/#create_cnr>`__.

        :param agreement_id: ID of the learning agreement.
        """
        await self.connection.post("services/mobility/create_cnr", la_id=agreement_id)

    async def create_version(
        self,
        agreement_id: str,
        copy_from_final_version: bool | None = None,
        copy_from_version_id: str | None = None,
    ) -> str:
        """
        Make a new version of a learning agreement.

        USOS API: `mobility/create_draft <https://apps.usos.pwr.edu.pl/developers/api/services/mobility/#create_draft>`__.

        :param agreement_id: ID of the learning agreement.
        :param copy_from_final_version: Copy the entries of the final version.
        :param copy_from_version_id: ID of the version whose entries are copied.
        :return: ID of the version.
        """
        response = await self.connection.post(
            "services/mobility/create_draft",
            la_id=agreement_id,
            copy_from_final_version=copy_from_final_version,
            copy_from=copy_from_version_id,
        )
        return str(response)

    async def approve_version(
        self,
        version_id: str,
    ) -> None:
        """
        Approve a version of a learning agreement in the name of the current user.

        USOS API: `mobility/approve <https://apps.usos.pwr.edu.pl/developers/api/services/mobility/#approve>`__.

        :param version_id: ID of the version.
        """
        await self.connection.post("services/mobility/approve", version_id=version_id)

    async def cancel_approvals(
        self,
        version_id: str,
    ) -> None:
        """
        Take back the approvals of a version of a learning agreement.

        USOS API: `mobility/cancel_approvals <https://apps.usos.pwr.edu.pl/developers/api/services/mobility/#cancel_approvals>`__.

        :param version_id: ID of the version.
        """
        await self.connection.post(
            "services/mobility/cancel_approvals", version_id=version_id
        )

    async def cancel_version(
        self,
        version_id: str,
    ) -> str:
        """
        Cancel a version of a learning agreement.

        USOS API: `mobility/cancel_version <https://apps.usos.pwr.edu.pl/developers/api/services/mobility/#cancel_version>`__.

        :param version_id: ID of the version.
        :return: ID of the learning agreement.
        """
        response = await self.connection.post(
            "services/mobility/cancel_version", version_id=version_id
        )
        return str(response)

    async def delete_version(
        self,
        version_id: str,
    ) -> str:
        """
        Delete an empty version of a learning agreement.

        USOS API: `mobility/delete_version <https://apps.usos.pwr.edu.pl/developers/api/services/mobility/#delete_version>`__.

        :param version_id: ID of the version.
        :return: ID of the learning agreement.
        """
        response = await self.connection.post(
            "services/mobility/delete_version", version_id=version_id
        )
        return str(response)

    async def create_component(
        self,
        version_id: str,
        copy_from_component_id: str | None = None,
        component_type: str | None = None,
        table: str | None = None,
        course_id: str | None = None,
        points_type_id: str | None = None,
        points_count: float | None = None,
        los_id: str | None = None,
        los_code: str | None = None,
        course_name: str | None = None,
        loi_id: str | None = None,
        courses_time: str | None = None,
        ects_credits: float | None = None,
        recognition_conditions: str | None = None,
        short_description: str | None = None,
        changes_description: str | None = None,
        added_reason_id: str | None = None,
        fields: Fields = None,
    ) -> LearningAgreementComponent:
        """
        Add an entry to a version of a learning agreement.

        USOS API: `mobility/create_component <https://apps.usos.pwr.edu.pl/developers/api/services/mobility/#create_component>`__.

        :param version_id: ID of the version.
        :param copy_from_component_id: ID of the entry to copy. Without it ``component_type`` is needed.
        :param component_type: ``points``, ``internal_course``, ``external_course`` or ``mobility_window``.
        :param table: The table of the learning agreement, ``A``, ``B`` or ``C``; needed for exchanges of the type ``semester``.
        :param course_id: ID of the course at the own university.
        :param points_type_id: ID of the points type.
        :param points_count: The number of points.
        :param los_id: ID of the course at the other university (learning opportunity specification).
        :param los_code: The code of the course at the other university.
        :param course_name: The name of the course at the other university.
        :param loi_id: ID of the run of the course at the other university (learning opportunity instance).
        :param courses_time: The part of the academic year, for example ``1/2``.
        :param ects_credits: The number of ECTS credits.
        :param recognition_conditions: The conditions of recognition.
        :param short_description: A short description.
        :param changes_description: A short description of the change.
        :param added_reason_id: ID of the reason for adding the entry.
        :param fields: The fields you want to get.
        :return: The entry.
        """
        response = await self.connection.post(
            "services/mobility/create_component",
            version_id=version_id,
            copy_from=copy_from_component_id,
            type=component_type,
            la_table=table,
            course_id=course_id,
            points_type_id=points_type_id,
            points_count=points_count,
            los_id=los_id,
            los_code=los_code,
            course_name=course_name,
            loi_id=loi_id,
            courses_time=courses_time,
            ects_credits=ects_credits,
            recognition_conditions=recognition_conditions,
            short_description=short_description,
            changes_description=changes_description,
            added_reason_id=added_reason_id,
            fields=fields,
        )
        return LearningAgreementComponent.model_validate(response)

    async def update_component(
        self,
        component_id: str,
        course_id: str | None = None,
        points_type_id: str | None = None,
        points_count: float | None = None,
        los_id: str | None = None,
        los_code: str | None = None,
        course_name: str | None = None,
        loi_id: str | None = None,
        courses_time: str | None = None,
        ects_credits: float | None = None,
        recognition_conditions: str | None = None,
        short_description: str | None = None,
        changes_description: str | None = None,
        added_reason_id: str | None = None,
        fields: Fields = None,
    ) -> LearningAgreementComponent:
        """
        Change an entry of a learning agreement. What is left out stays as it is.

        USOS API: `mobility/update_component <https://apps.usos.pwr.edu.pl/developers/api/services/mobility/#update_component>`__.

        :param component_id: ID of the component.
        :param course_id: ID of the course at the own university.
        :param points_type_id: ID of the points type.
        :param points_count: The number of points.
        :param los_id: ID of the course at the other university (learning opportunity specification).
        :param los_code: The code of the course at the other university.
        :param course_name: The name of the course at the other university.
        :param loi_id: ID of the run of the course at the other university (learning opportunity instance).
        :param courses_time: The part of the academic year, for example ``1/2``.
        :param ects_credits: The number of ECTS credits.
        :param recognition_conditions: The conditions of recognition.
        :param short_description: A short description.
        :param changes_description: A short description of the change.
        :param added_reason_id: ID of the reason for adding the entry.
        :param fields: The fields you want to get.
        :return: The entry.
        """
        response = await self.connection.post(
            "services/mobility/update_component",
            component_id=component_id,
            course_id=course_id,
            points_type_id=points_type_id,
            points_count=points_count,
            los_id=los_id,
            los_code=los_code,
            course_name=course_name,
            loi_id=loi_id,
            courses_time=courses_time,
            ects_credits=ects_credits,
            recognition_conditions=recognition_conditions,
            short_description=short_description,
            changes_description=changes_description,
            added_reason_id=added_reason_id,
            fields=fields,
        )
        return LearningAgreementComponent.model_validate(response)

    async def delete_component(
        self,
        component_id: str,
        reason_id: str | None = None,
        changes_description: str | None = None,
    ) -> None:
        """
        Delete an entry of a learning agreement.

        USOS API: `mobility/delete_component <https://apps.usos.pwr.edu.pl/developers/api/services/mobility/#delete_component>`__.

        :param component_id: ID of the component.
        :param reason_id: ID of the reason.
        :param changes_description: A short description of the change.
        """
        await self.connection.post(
            "services/mobility/delete_component",
            component_id=component_id,
            removed_reason_id=reason_id,
            changes_description=changes_description,
        )

    async def create_external_user(
        self,
        first_name: str,
        last_name: str,
        email: str,
        mobility_id: str,
        fields: Fields = None,
    ) -> MobilityExternalUser:
        """
        Add a contact person at the other institution.

        USOS API: `mobility/create_external_user <https://apps.usos.pwr.edu.pl/developers/api/services/mobility/#create_external_user>`__.

        :param first_name: The first name.
        :param last_name: The last name.
        :param email: The e-mail address.
        :param mobility_id: ID of the exchange for which this is the contact person.
        :param fields: The fields you want to get.
        :return: The person.
        """
        response = await self.connection.post(
            "services/mobility/create_external_user",
            first_name=first_name,
            last_name=last_name,
            email=email,
            mobility_id=mobility_id,
            fields=fields,
        )
        return MobilityExternalUser.model_validate(response)

    async def update_external_user(
        self,
        external_user_id: str,
        first_name: str,
        last_name: str,
        email: str,
        fields: Fields = None,
    ) -> MobilityExternalUser:
        """
        Change a contact person at the other institution.

        USOS API: `mobility/update_external_user <https://apps.usos.pwr.edu.pl/developers/api/services/mobility/#update_external_user>`__.

        :param external_user_id: ID of the external user.
        :param first_name: The first name.
        :param last_name: The last name.
        :param email: The e-mail address.
        :param fields: The fields you want to get.
        :return: The person.
        """
        response = await self.connection.post(
            "services/mobility/update_external_user",
            id=external_user_id,
            first_name=first_name,
            last_name=last_name,
            email=email,
            fields=fields,
        )
        return MobilityExternalUser.model_validate(response)

    async def update_decision(
        self,
        decision_id: str,
        term_id: str,
        agreement_id: str,
        decision_type: str,
        decision_date: date,
        deadline_date: date,
        stage_id: str | None = None,
        comment: str | None = None,
        fields: Fields = None,
    ) -> MobilityDecision:
        """
        Change a decision about what is recognised.

        USOS API: `mobility/update_decision <https://apps.usos.pwr.edu.pl/developers/api/services/mobility/#update_decision>`__.

        :param decision_id: ID of the decision.
        :param term_id: ID of the term.
        :param agreement_id: ID of the learning agreement.
        :param decision_type: ``substitution`` or ``modification``.
        :param decision_date: The day of the decision.
        :param deadline_date: The last day for changes in USOSweb.
        :param stage_id: ID of the stage of the study programme.
        :param comment: A comment.
        :param fields: The fields you want to get.
        :return: The decision.
        """
        response = await self.connection.post(
            "services/mobility/update_decision",
            id=decision_id,
            term_id=term_id,
            la_id=agreement_id,
            decision_type=decision_type,
            decision_date=decision_date,
            deadline_date=deadline_date,
            stage_id=stage_id,
            comment=comment,
            fields=fields,
        )
        return MobilityDecision.model_validate(response)

    async def link_decision(
        self,
        agreement_id: str,
        decision_id: str,
    ) -> None:
        """
        Connect a learning agreement with a decision that exists.

        USOS API: `mobility/la_to_decision <https://apps.usos.pwr.edu.pl/developers/api/services/mobility/#la_to_decision>`__.

        :param agreement_id: ID of the learning agreement.
        :param decision_id: ID of the decision.
        """
        await self.connection.post(
            "services/mobility/la_to_decision",
            la_id=agreement_id,
            decision_id=decision_id,
        )

    async def update_decision_course(
        self,
        course_id: str,
        decision_id: str,
        decision_type: str,
        comment: str,
    ) -> None:
        """
        Change a course that a decision recognises.

        USOS API: `mobility/update_decision_course <https://apps.usos.pwr.edu.pl/developers/api/services/mobility/#update_decision_course>`__.

        :param course_id: ID of the course within the decision.
        :param decision_id: ID of the decision.
        :param decision_type: The type of the course.
        :param comment: A comment.
        """
        await self.connection.post(
            "services/mobility/update_decision_course",
            id=course_id,
            decision_id=decision_id,
            decision_type=decision_type,
            comment=comment,
        )

    async def delete_decision_course(
        self,
        course_id: str,
    ) -> None:
        """
        Delete a course from a decision.

        USOS API: `mobility/delete_decisions_course <https://apps.usos.pwr.edu.pl/developers/api/services/mobility/#delete_decisions_course>`__.

        :param course_id: ID of the course within the decision.
        """
        await self.connection.post(
            "services/mobility/delete_decisions_course", id=course_id
        )

    async def update_decision_points(
        self,
        points_id: str,
        decision_id: str,
        decision_type: str,
        comment: str,
    ) -> None:
        """
        Change points that a decision recognises.

        USOS API: `mobility/update_decision_points <https://apps.usos.pwr.edu.pl/developers/api/services/mobility/#update_decision_points>`__.

        :param points_id: ID of the points.
        :param decision_id: ID of the decision.
        :param decision_type: The type of the points.
        :param comment: A comment.
        """
        await self.connection.post(
            "services/mobility/update_decision_points",
            id=points_id,
            decision_id=decision_id,
            decision_type=decision_type,
            comment=comment,
        )

    async def delete_decision_points(
        self,
        points_id: str,
    ) -> None:
        """
        Delete points from a decision.

        USOS API: `mobility/delete_decisions_points <https://apps.usos.pwr.edu.pl/developers/api/services/mobility/#delete_decisions_points>`__.

        :param points_id: ID of the points.
        """
        await self.connection.post(
            "services/mobility/delete_decisions_points", id=points_id
        )

    async def update_external_course(
        self,
        external_course_id: str,
        decision_id: str,
        grade: str,
        name_en: str,
        language_id: str,
        comment: str,
        ects_credits: float,
        grades_count: int,
        grades_sum: float,
    ) -> None:
        """
        Change a course that a student took abroad.

        USOS API: `mobility/update_external_course <https://apps.usos.pwr.edu.pl/developers/api/services/mobility/#update_external_course>`__.

        :param external_course_id: ID of the external course.
        :param decision_id: ID of the decision.
        :param grade: The grade.
        :param name_en: The English name.
        :param language_id: ID of the language.
        :param comment: A comment.
        :param ects_credits: The number of ECTS credits.
        :param grades_count: The number of grades.
        :param grades_sum: The sum of the grades.
        """
        await self.connection.post(
            "services/mobility/update_external_course",
            id=external_course_id,
            decision_id=decision_id,
            grade=grade,
            name_en=name_en,
            language_id=language_id,
            comment=comment,
            ects_credits=ects_credits,
            grades_count=grades_count,
            grades_sum=grades_sum,
        )

    async def delete_external_course(
        self,
        external_course_id: str,
    ) -> None:
        """
        Delete a course that a student took abroad.

        USOS API: `mobility/delete_external_course <https://apps.usos.pwr.edu.pl/developers/api/services/mobility/#delete_external_course>`__.

        :param external_course_id: ID of the external course.
        """
        await self.connection.post(
            "services/mobility/delete_external_course", id=external_course_id
        )

    async def update_external_course_unit(
        self,
        external_course_id: str,
        decision_id: str,
        class_type_id: str,
        grade: str,
        hours_count: int,
    ) -> None:
        """
        Change the classes of one type in a course abroad.

        USOS API: `mobility/update_external_unit <https://apps.usos.pwr.edu.pl/developers/api/services/mobility/#update_external_unit>`__.

        :param external_course_id: ID of the external course.
        :param decision_id: ID of the decision.
        :param class_type_id: ID of the class type.
        :param grade: The grade.
        :param hours_count: The number of hours.
        """
        await self.connection.post(
            "services/mobility/update_external_unit",
            external_course_id=external_course_id,
            decision_id=decision_id,
            classtype_id=class_type_id,
            grade=grade,
            hours_count=hours_count,
        )

    async def delete_external_course_unit(
        self,
        external_course_id: str,
        decision_id: str,
        class_type_id: str,
    ) -> None:
        """
        Delete the classes of one type from a course abroad.

        USOS API: `mobility/delete_external_unit <https://apps.usos.pwr.edu.pl/developers/api/services/mobility/#delete_external_unit>`__.

        :param external_course_id: ID of the external course.
        :param decision_id: ID of the decision.
        :param class_type_id: ID of the class type.
        """
        await self.connection.post(
            "services/mobility/delete_external_unit",
            external_course_id=external_course_id,
            decision_id=decision_id,
            classtype_id=class_type_id,
        )
