from datetime import date

from ..models import (
    CourseUnit,
    Meeting,
    MeetingDate,
    MeetingNote,
    MeetingNoteContent,
    MeetingParticipant,
    MeetingReason,
)
from .base import Fields, Service


class MeetingService(Service):
    """
    Meetings for which students sign up, for example office hours.
    """

    async def get_available_meetings(
        self,
        fields: Fields = None,
    ) -> list[Meeting]:
        """
        Get all meetings that the current user can attend.

        USOS API: `meetings/available_meetings <https://apps.usos.pwr.edu.pl/developers/api/services/meetings/#available_meetings>`__.

        :param fields: The fields you want to get.
        :return: The meetings.
        """
        response = await self.connection.post(
            "services/meetings/available_meetings", fields=fields
        )
        return [Meeting.model_validate(item) for item in response]

    async def get_course_meetings(
        self,
        course_id: str,
        fields: Fields = None,
    ) -> list[Meeting]:
        """
        Get the meetings of a course that the current user attends.

        USOS API: `meetings/course_meetings <https://apps.usos.pwr.edu.pl/developers/api/services/meetings/#course_meetings>`__.

        :param course_id: ID of the course.
        :param fields: The fields you want to get.
        :return: The meetings.
        """
        response = await self.connection.post(
            "services/meetings/course_meetings", course_id=course_id, fields=fields
        )
        return [Meeting.model_validate(item) for item in response]

    async def get_course_units_with_meetings(
        self,
        fields: Fields = None,
    ) -> list[CourseUnit]:
        """
        Get the course units of the current user that have meetings.

        USOS API: `meetings/courses_with_meetings <https://apps.usos.pwr.edu.pl/developers/api/services/meetings/#courses_with_meetings>`__.

        :param fields: The fields you want to get.
        :return: The course units.
        """
        response = await self.connection.post(
            "services/meetings/courses_with_meetings", fields=fields
        )
        return [CourseUnit.model_validate(item) for item in response]

    async def get_lecturer_meetings(
        self,
        user_id: str | int | None = None,
        fields: Fields = None,
    ) -> list[Meeting]:
        """
        Get the meetings that a user runs as a lecturer.

        USOS API: `meetings/lecturer <https://apps.usos.pwr.edu.pl/developers/api/services/meetings/#lecturer>`__.

        :param user_id: ID of the user; the current user if left out.
        :param fields: The fields you want to get.
        :return: The meetings.
        """
        response = await self.connection.post(
            "services/meetings/lecturer", user_id=user_id, fields=fields
        )
        return [Meeting.model_validate(item) for item in response]

    async def get_meeting(
        self,
        meeting_id: str,
        fields: Fields = None,
    ) -> Meeting:
        """
        Get a meeting.

        USOS API: `meetings/meeting <https://apps.usos.pwr.edu.pl/developers/api/services/meetings/#meeting>`__.

        :param meeting_id: ID of the meeting.
        :param fields: The fields you want to get.
        :return: The meeting.
        """
        response = await self.connection.post(
            "services/meetings/meeting", meeting_id=meeting_id, fields=fields
        )
        return Meeting.model_validate(response)

    async def get_meetings(
        self,
        meeting_ids: list[str],
        fields: Fields = None,
    ) -> dict[str, Meeting]:
        """
        Get several meetings.

        USOS API: `meetings/meetings <https://apps.usos.pwr.edu.pl/developers/api/services/meetings/#meetings>`__.

        :param meeting_ids: IDs of the meetings.
        :param fields: The fields you want to get.
        :return: The meetings by ID; those that do not exist are left out.
        """
        response = await self.connection.post(
            "services/meetings/meetings", meeting_ids=meeting_ids, fields=fields
        )
        return {
            key: Meeting.model_validate(value)
            for key, value in response.items()
            if value is not None
        }

    async def get_meeting_dates(
        self,
        meeting_id: str,
        fields: Fields = None,
    ) -> list[MeetingDate]:
        """
        Get the dates of a meeting for which the current user can sign up.

        USOS API: `meetings/search_meeting_dates <https://apps.usos.pwr.edu.pl/developers/api/services/meetings/#search_meeting_dates>`__.

        :param meeting_id: ID of the meeting.
        :param fields: The fields you want to get.
        :return: The meeting dates.
        """
        response = await self.connection.post(
            "services/meetings/search_meeting_dates",
            meeting_id=meeting_id,
            fields=fields,
        )
        return [MeetingDate.model_validate(item) for item in response]

    async def get_all_meeting_dates(
        self,
        meeting_id: str,
        fields: Fields = None,
    ) -> list[MeetingDate]:
        """
        Get all dates of a meeting.

        USOS API: `meetings/meeting_all_dates <https://apps.usos.pwr.edu.pl/developers/api/services/meetings/#meeting_all_dates>`__.

        :param meeting_id: ID of the meeting.
        :param fields: The fields you want to get.
        :return: The meeting dates.
        """
        response = await self.connection.post(
            "services/meetings/meeting_all_dates", meeting_id=meeting_id, fields=fields
        )
        return [MeetingDate.model_validate(item) for item in response]

    async def get_open_dates_of_lecturer(
        self,
        lecturer_id: str,
        fields: Fields = None,
    ) -> list[MeetingDate]:
        """
        Get the dates of the open meetings of a lecturer.

        USOS API: `meetings/open_meeting_dates <https://apps.usos.pwr.edu.pl/developers/api/services/meetings/#open_meeting_dates>`__.

        :param lecturer_id: ID of the lecturer.
        :param fields: The fields you want to get.
        :return: The meeting dates.
        """
        response = await self.connection.post(
            "services/meetings/open_meeting_dates",
            lecturer_id=lecturer_id,
            fields=fields,
        )
        return [MeetingDate.model_validate(item) for item in response]

    async def get_dates_of_lecturer(
        self,
        lecturer_id: str,
        start: date | None = None,
        days: int | None = None,
        fields: Fields = None,
    ) -> list[MeetingDate]:
        """
        Get the dates of the meetings of a lecturer in a period.

        USOS API: `meetings/user_calendar <https://apps.usos.pwr.edu.pl/developers/api/services/meetings/#user_calendar>`__.

        :param lecturer_id: ID of the lecturer.
        :param start: The first day; today if left out.
        :param days: The number of days; 7 if left out.
        :param fields: The fields you want to get.
        :return: The meeting dates.
        """
        response = await self.connection.post(
            "services/meetings/user_calendar",
            lecturer_id=lecturer_id,
            start=start,
            days=days,
            fields=fields,
        )
        return [MeetingDate.model_validate(item) for item in response]

    async def get_meeting_date(
        self,
        meeting_date_id: str,
        fields: Fields = None,
    ) -> MeetingDate:
        """
        Get a date of a meeting.

        USOS API: `meetings/meeting_date <https://apps.usos.pwr.edu.pl/developers/api/services/meetings/#meeting_date>`__.

        :param meeting_date_id: ID of the date.
        :param fields: The fields you want to get.
        :return: The meeting date.
        """
        response = await self.connection.post(
            "services/meetings/meeting_date",
            meeting_date_id=meeting_date_id,
            fields=fields,
        )
        return MeetingDate.model_validate(response)

    async def get_meeting_dates_by_ids(
        self,
        meeting_date_ids: list[str],
        fields: Fields = None,
    ) -> dict[str, MeetingDate]:
        """
        Get several dates of meetings.

        USOS API: `meetings/meeting_dates <https://apps.usos.pwr.edu.pl/developers/api/services/meetings/#meeting_dates>`__.

        :param meeting_date_ids: IDs of the dates.
        :param fields: The fields you want to get.
        :return: The meeting dates by ID; those that do not exist are left out.
        """
        response = await self.connection.post(
            "services/meetings/meeting_dates",
            meeting_date_ids=meeting_date_ids,
            fields=fields,
        )
        return {
            key: MeetingDate.model_validate(value)
            for key, value in response.items()
            if value is not None
        }

    async def get_user_sign_ups(
        self,
        fields: Fields = None,
    ) -> list[MeetingParticipant]:
        """
        Get everything that the current user has signed up for.

        USOS API: `meetings/cart <https://apps.usos.pwr.edu.pl/developers/api/services/meetings/#cart>`__.

        :param fields: The fields you want to get.
        :return: The meeting participants.
        """
        response = await self.connection.post("services/meetings/cart", fields=fields)
        return [MeetingParticipant.model_validate(item) for item in response]

    async def get_participant(
        self,
        participant_id: str,
        fields: Fields = None,
    ) -> MeetingParticipant:
        """
        Get one participant of a meeting.

        USOS API: `meetings/participant <https://apps.usos.pwr.edu.pl/developers/api/services/meetings/#participant>`__.

        :param participant_id: ID of the participant.
        :param fields: The fields you want to get.
        :return: The meeting participant.
        """
        response = await self.connection.post(
            "services/meetings/participant",
            participant_id=participant_id,
            fields=fields,
        )
        return MeetingParticipant.model_validate(response)

    async def get_participants(
        self,
        meeting_date_id: str,
        fields: Fields = None,
    ) -> list[MeetingParticipant]:
        """
        Get the people who signed up for a date of a meeting.

        USOS API: `meetings/meeting_date_participants <https://apps.usos.pwr.edu.pl/developers/api/services/meetings/#meeting_date_participants>`__.

        :param meeting_date_id: ID of the date.
        :param fields: The fields you want to get.
        :return: The meeting participants.
        """
        response = await self.connection.post(
            "services/meetings/meeting_date_participants",
            meeting_date_id=meeting_date_id,
            fields=fields,
        )
        return [MeetingParticipant.model_validate(item) for item in response]

    async def get_meeting_reasons(
        self,
        fac_id: str,
        with_parents: bool | None = None,
        fields: Fields = None,
    ) -> list[MeetingReason]:
        """
        Get the reasons for a meeting that students can choose from.

        USOS API: `meetings/get_meeting_substantiations <https://apps.usos.pwr.edu.pl/developers/api/services/meetings/#get_meeting_substantiations>`__.

        :param fac_id: ID of the faculty.
        :param with_parents: Also reasons of the units above this faculty; true if left out.
        :param fields: The fields you want to get.
        :return: The meeting reasons.
        """
        response = await self.connection.post(
            "services/meetings/get_meeting_substantiations",
            fac_id=fac_id,
            with_parents=with_parents,
            fields=fields,
        )
        return [MeetingReason.model_validate(item) for item in response]

    async def get_rejection_reasons(
        self,
        fac_id: str,
        with_parents: bool | None = None,
        fields: Fields = None,
    ) -> list[MeetingReason]:
        """
        Get the reasons for turning somebody down that lecturers can choose from.

        USOS API: `meetings/get_rejection_substantiations <https://apps.usos.pwr.edu.pl/developers/api/services/meetings/#get_rejection_substantiations>`__.

        :param fac_id: ID of the faculty.
        :param with_parents: Also reasons of the units above this faculty; true if left out.
        :param fields: The fields you want to get.
        :return: The meeting reasons.
        """
        response = await self.connection.post(
            "services/meetings/get_rejection_substantiations",
            fac_id=fac_id,
            with_parents=with_parents,
            fields=fields,
        )
        return [MeetingReason.model_validate(item) for item in response]

    async def sign_up(
        self,
        meeting_date_id: str,
        reason_id: str,
        reason_message: str | None = None,
    ) -> None:
        """
        Sign the current user up for a date of a meeting.

        USOS API: `meetings/sign_up <https://apps.usos.pwr.edu.pl/developers/api/services/meetings/#sign_up>`__.

        :param meeting_date_id: ID of the date.
        :param reason_id: ID of the reason.
        :param reason_message: The reason in the user's own words.
        """
        await self.connection.post(
            "services/meetings/sign_up",
            meeting_date_id=meeting_date_id,
            substantiation_id=reason_id,
            substantiation_message=reason_message,
        )

    async def sign_off(
        self,
        meeting_date_id: str,
        message_lang_code: str | None = None,
    ) -> None:
        """
        Sign the current user off from a date of a meeting.

        USOS API: `meetings/sign_off <https://apps.usos.pwr.edu.pl/developers/api/services/meetings/#sign_off>`__.

        :param meeting_date_id: ID of the date.
        :param message_lang_code: The language of the message to people whose place in the queue changes, ``pl`` or ``en``; Polish if left out.
        """
        await self.connection.post(
            "services/meetings/sign_off",
            meeting_date_id=meeting_date_id,
            message_lang_code=message_lang_code,
        )

    async def accept_participant(
        self,
        participant_id: str,
        message_lang_code: str | None = None,
    ) -> None:
        """
        Accept a participant as the lecturer.

        USOS API: `meetings/accept_participant <https://apps.usos.pwr.edu.pl/developers/api/services/meetings/#accept_participant>`__.

        :param participant_id: ID of the participant.
        :param message_lang_code: The language of the message to people whose place in the queue changes, ``pl`` or ``en``; Polish if left out.
        """
        await self.connection.post(
            "services/meetings/accept_participant",
            participant_id=participant_id,
            message_lang_code=message_lang_code,
        )

    async def reject_participant(
        self,
        participant_id: str,
        reason_id: str | None = None,
        reason_message: str | None = None,
        message_lang_code: str | None = None,
    ) -> None:
        """
        Turn a participant down as the lecturer.

        USOS API: `meetings/reject_participant <https://apps.usos.pwr.edu.pl/developers/api/services/meetings/#reject_participant>`__.

        :param participant_id: ID of the participant.
        :param reason_id: ID of the reason.
        :param reason_message: The reason in the user's own words.
        :param message_lang_code: The language of the message to people whose place in the queue changes, ``pl`` or ``en``; Polish if left out.
        """
        await self.connection.post(
            "services/meetings/reject_participant",
            participant_id=participant_id,
            substantiation_id=reason_id,
            substantiation_message=reason_message,
            message_lang_code=message_lang_code,
        )

    async def get_dates_of_own_meeting(
        self,
        meeting_id: str,
        fields: Fields = None,
    ) -> list[MeetingDate]:
        """
        Get the dates of a meeting that the current user runs as a lecturer.

        USOS API: `meetings/lecturer_meeting_dates <https://apps.usos.pwr.edu.pl/developers/api/services/meetings/#lecturer_meeting_dates>`__.

        :param meeting_id: ID of the meeting.
        :param fields: The fields you want to get.
        :return: The meeting dates.
        """
        response = await self.connection.post(
            "services/meetings/lecturer_meeting_dates",
            meeting_id=meeting_id,
            fields=fields,
        )
        return [MeetingDate.model_validate(item) for item in response]

    async def get_participants_by_ids(
        self,
        participant_ids: list[str],
        fields: Fields = None,
    ) -> dict[str, MeetingParticipant]:
        """
        Get several participants of meetings.

        USOS API: `meetings/participants <https://apps.usos.pwr.edu.pl/developers/api/services/meetings/#participants>`__.

        :param participant_ids: IDs of the participants.
        :param fields: The fields you want to get.
        :return: The participants by ID; those that do not exist are left out.
        """
        response = await self.connection.post(
            "services/meetings/participants",
            participant_ids=participant_ids,
            fields=fields,
        )
        return {
            key: MeetingParticipant.model_validate(value)
            for key, value in response.items()
            if value is not None
        }

    async def get_reason(
        self,
        reason_id: str,
        fields: Fields = None,
    ) -> MeetingReason:
        """
        Get a reason for a meeting or for turning somebody down.

        USOS API: `meetings/substantiation <https://apps.usos.pwr.edu.pl/developers/api/services/meetings/#substantiation>`__.

        :param reason_id: ID of the reason.
        :param fields: The fields you want to get.
        :return: The reason.
        """
        response = await self.connection.post(
            "services/meetings/substantiation", id=reason_id, fields=fields
        )
        return MeetingReason.model_validate(response)

    async def get_note(
        self,
        note_id: str,
        fields: Fields = None,
    ) -> MeetingNote:
        """
        Get a note about a user.

        USOS API: `meetings/note <https://apps.usos.pwr.edu.pl/developers/api/services/meetings/#note>`__.

        :param note_id: ID of the note.
        :param fields: The fields you want to get.
        :return: The note.
        """
        response = await self.connection.post(
            "services/meetings/note", id=note_id, fields=fields
        )
        return MeetingNote.model_validate(response)

    async def find_note(
        self,
        fac_id: str,
        term_id: str,
        user_id: str,
        note_type: str,
        fields: Fields = None,
    ) -> MeetingNoteContent:
        """
        Get the note about a user from one faculty and one term.

        USOS API: `meetings/get_note <https://apps.usos.pwr.edu.pl/developers/api/services/meetings/#get_note>`__.

        :param fac_id: ID of the faculty.
        :param term_id: ID of the term.
        :param user_id: ID of the user whom the note is about.
        :param note_type: ``private`` or ``public``.
        :param fields: The fields you want to get.
        :return: The text of the note.
        """
        response = await self.connection.post(
            "services/meetings/get_note",
            fac_id=fac_id,
            term_id=term_id,
            user_id=user_id,
            note_type=note_type,
            fields=fields,
        )
        return MeetingNoteContent.model_validate(response)

    async def save_note(
        self,
        fac_id: str,
        term_id: str,
        user_id: str,
        note_type: str,
        content: str,
    ) -> None:
        """
        Write a note about a user. It replaces the note of the same type from the same faculty and term.

        USOS API: `meetings/put_note <https://apps.usos.pwr.edu.pl/developers/api/services/meetings/#put_note>`__.

        :param fac_id: ID of the faculty.
        :param term_id: ID of the term.
        :param user_id: ID of the user whom the note is about.
        :param note_type: ``private`` or ``public``.
        :param content: The text.
        """
        await self.connection.post(
            "services/meetings/put_note",
            fac_id=fac_id,
            term_id=term_id,
            user_id=user_id,
            note_type=note_type,
            content=content,
        )

    async def delete_note(
        self,
        note_id: str,
        note_type: str,
    ) -> None:
        """
        Delete a note about a user.

        USOS API: `meetings/delete_note <https://apps.usos.pwr.edu.pl/developers/api/services/meetings/#delete_note>`__.

        :param note_id: ID of the note.
        :param note_type: ``private`` or ``public``.
        """
        await self.connection.post(
            "services/meetings/delete_note", note_id=note_id, note_type=note_type
        )

    async def generate_dates(
        self,
        start_date: date,
        end_date: date,
        number: int,
        frequency: str,
        use_calendar: bool | None = None,
        week_day: int | None = None,
        fac_id: str | None = None,
        start_even: bool | None = None,
    ) -> list[str]:
        """
        Work out the dates of a meeting that repeats. Nothing is saved.

        USOS API: `meetings/generate_meeting_dates <https://apps.usos.pwr.edu.pl/developers/api/services/meetings/#generate_meeting_dates>`__.

        :param start_date: The first day of the period.
        :param end_date: The last day of the period.
        :param number: How many dates to make.
        :param frequency: ``daily``, ``weekly``, ``week_days``, ``weekends``, ``biweekly_odd``, ``biweekly_even`` or ``monthly``.
        :param use_calendar: Leave out the days off in the academic calendar.
        :param week_day: The number of the day of the week, for frequencies that need it.
        :param fac_id: ID of the faculty whose calendar is used.
        :param start_even: Start from an even week.
        :return: The dates as text.
        """
        response = await self.connection.post(
            "services/meetings/generate_meeting_dates",
            start_date=start_date,
            end_date=end_date,
            number=number,
            frequency=frequency,
            use_calendar=use_calendar,
            week_day=week_day,
            fac_id=fac_id,
            start_even=start_even,
        )
        return [str(item) for item in response]

    async def sign_up_user(
        self,
        user_id: str,
        meeting_date_id: str,
        status: str | None = None,
        reason_id: str | None = None,
        reason_message: str | None = None,
    ) -> None:
        """
        Sign another user up for a date of a meeting as the lecturer.

        USOS API: `meetings/sign_up_specific_user <https://apps.usos.pwr.edu.pl/developers/api/services/meetings/#sign_up_specific_user>`__.

        :param user_id: ID of the user.
        :param meeting_date_id: ID of the date.
        :param status: ``accepted`` or ``waiting``; the former if left out.
        :param reason_id: ID of the reason.
        :param reason_message: The reason in own words.
        """
        await self.connection.post(
            "services/meetings/sign_up_specific_user",
            user_id=user_id,
            meeting_date_id=meeting_date_id,
            status=status,
            substantiation_id=reason_id,
            substantiation_message=reason_message,
        )

    async def sign_up_external_person(
        self,
        meeting_date_id: str,
        first_name: str,
        last_name: str,
        status: str | None = None,
        email: str | None = None,
        contact_data: str | None = None,
        reason_id: str | None = None,
        reason_message: str | None = None,
    ) -> None:
        """
        Sign a person who is not in USOS up for a date of a meeting as the lecturer.

        USOS API: `meetings/sign_up_non_usos_person <https://apps.usos.pwr.edu.pl/developers/api/services/meetings/#sign_up_non_usos_person>`__.

        :param meeting_date_id: ID of the date.
        :param first_name: The first name.
        :param last_name: The last name.
        :param status: ``accepted`` or ``waiting``; the former if left out.
        :param email: The e-mail address.
        :param contact_data: Other contact data.
        :param reason_id: ID of the reason.
        :param reason_message: The reason in own words.
        """
        await self.connection.post(
            "services/meetings/sign_up_non_usos_person",
            meeting_date_id=meeting_date_id,
            first_name=first_name,
            last_name=last_name,
            status=status,
            email=email,
            contact_data=contact_data,
            substantiation_id=reason_id,
            substantiation_message=reason_message,
        )
