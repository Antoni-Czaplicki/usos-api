import warnings
from typing import Any

from ..logger import get_logger
from ..models import ClassGroup, CommonGroup, Group, Term
from .base import Fields, Service

_LOGGER = get_logger("GroupService")

DEFAULT_FIELDS = ["course_unit_id", "group_number", "course_name"]


def _groups_of_a_person(
    response: dict[str, Any], active_terms_only: bool, ongoing_terms_only: bool
) -> list[Group]:
    """
    Read the groups, which the API sorts by term.
    """
    if active_terms_only and ongoing_terms_only:
        _LOGGER.warning(
            "Both active_terms_only and ongoing_terms_only are set to True. It is recommended to use only one of them."
        )
    terms = [Term.model_validate(term) for term in response["terms"]]
    term_ids = {term.id for term in terms if term.is_ongoing or not ongoing_terms_only}
    return [
        Group.model_validate({**group, "term_id": term_id})
        for term_id, groups in response["groups"].items()
        if term_id in term_ids
        for group in groups
    ]


def _warn_about_user_id(user_id: int | None) -> None:
    if user_id is not None:
        warnings.warn(
            "user_id has no effect, the API always returns the groups of the current user",
            stacklevel=3,
        )


def _with_fields(fields: list[str], *required: str) -> list[str]:
    """
    Add the fields that are always needed, without changing the caller's list.
    """
    return fields + [field for field in required if field not in fields]


class GroupService(Service):
    """
    Class groups with their lecturers and participants.
    """

    async def get_groups_by_ids(
        self, group_ids: list[tuple[str, str]], fields: list[str] | None = None
    ) -> list[Group]:
        """
        Get groups by their IDs.

        USOS API: `groups/groups <https://apps.usos.pwr.edu.pl/developers/api/services/groups/#groups>`__.

        :param group_ids: The IDs of the groups to get. Each ID should be a tuple of course unit ID and group number.
        :param fields: The fields to include in the response.
        :return: The groups; those that do not exist are left out.
        """
        if not group_ids:
            return []
        if not fields:
            fields = DEFAULT_FIELDS
        fields = _with_fields(fields, "course_unit_id", "group_number")
        response = await self.connection.post(
            "services/groups/groups",
            group_ids=[f"({unit_id},{number})" for unit_id, number in group_ids],
            fields=fields,
        )
        return [Group.model_validate(group) for group in response.values() if group]

    async def get_group_by_id(
        self, group_id: str, course_unit_id: str, fields: list[str] | None = None
    ) -> Group:
        """
        Get a group by its number and course unit.

        USOS API: `groups/group <https://apps.usos.pwr.edu.pl/developers/api/services/groups/#group>`__.

        :param group_id: The number of the group, unique within the course unit.
        :param course_unit_id: The ID of the course unit.
        :param fields: The fields to include in the response.
        :return: The group.
        """
        if not fields:
            fields = ["course_unit_id", "group_number", "course_name", "participants"]
        fields = _with_fields(fields, "course_unit_id", "group_number")
        response = await self.connection.post(
            "services/groups/group",
            group_number=group_id,
            course_unit_id=course_unit_id,
            fields=fields,
        )
        return Group.model_validate(response)

    async def get_groups_for_lecturer(
        self,
        user_id: int | None = None,
        active_terms_only: bool = False,
        ongoing_terms_only: bool = False,
        fields: list[str] | None = None,
        lang: str = "en",
    ) -> list[Group]:
        """
        Get groups for a lecturer.

        USOS API: `groups/lecturer <https://apps.usos.pwr.edu.pl/developers/api/services/groups/#lecturer>`__.

        :param user_id: The ID of the lecturer to get groups for, or None to get groups for the current user.
        :param active_terms_only: Whether to only get groups from active terms. Apparently, this parameter does not always work as expected, so you can use `ongoing_terms_only` instead.
        :param ongoing_terms_only: Whether to only get groups from ongoing terms (filtered locally based on start and finish dates).
        :param fields: The fields to include in the response.
        :param lang: Either pl or en - resulting list of groups will be sorted by the course name in the specified language.
        :return: The groups.
        """
        response = await self.connection.post(
            "services/groups/lecturer",
            user_id=user_id,
            active_terms=active_terms_only,
            fields=_with_fields(fields or DEFAULT_FIELDS, "term_id"),
            lang=lang,
        )
        return _groups_of_a_person(response, active_terms_only, ongoing_terms_only)

    async def get_groups_for_participant(
        self,
        user_id: int | None = None,
        active_terms_only: bool = False,
        ongoing_terms_only: bool = False,
        fields: list[str] | None = None,
        lang: str = "en",
    ) -> list[Group]:
        """
        Get groups for a participant.

        USOS API: `groups/participant <https://apps.usos.pwr.edu.pl/developers/api/services/groups/#participant>`__, scopes: ``studies``.

        :param user_id: Has no effect, the API always returns the groups of the current user. Leave it out.
        :param active_terms_only: Whether to only get groups from active terms. Apparently, this parameter does not always work as expected, so you can use `ongoing_terms_only` instead.
        :param ongoing_terms_only: Whether to only get groups from ongoing terms (filtered locally based on start and finish dates).
        :param fields: The fields to include in the response.
        :param lang: Either pl or en - resulting list of groups will be sorted by the course name in the specified language.
        :return: The groups.
        """
        _warn_about_user_id(user_id)
        response = await self.connection.post(
            "services/groups/participant",
            active_terms=active_terms_only,
            fields=_with_fields(fields or DEFAULT_FIELDS, "term_id"),
            lang=lang,
        )
        return _groups_of_a_person(response, active_terms_only, ongoing_terms_only)

    async def get_groups_for_user(
        self,
        user_id: int | None = None,
        active_terms_only: bool = False,
        ongoing_terms_only: bool = False,
        fields: list[str] | None = None,
        lang: str = "en",
    ) -> list[Group]:
        """
        Get groups for a user.

        USOS API: `groups/user <https://apps.usos.pwr.edu.pl/developers/api/services/groups/#user>`__.

        :param user_id: Has no effect, the API always returns the groups of the current user. Leave it out.
        :param active_terms_only: Whether to only get groups from active terms. Apparently, this parameter does not always work as expected, so you can use `ongoing_terms_only` instead.
        :param ongoing_terms_only: Whether to only get groups from ongoing terms (filtered locally based on start and finish dates).
        :param fields: The fields to include in the response.
        :param lang: Either pl or en - resulting list of groups will be sorted by the course name in the specified language.
        :return: The groups.
        """
        _warn_about_user_id(user_id)
        response = await self.connection.post(
            "services/groups/user",
            active_terms=active_terms_only,
            fields=_with_fields(fields or DEFAULT_FIELDS, "term_id"),
            lang=lang,
        )
        return _groups_of_a_person(response, active_terms_only, ongoing_terms_only)

    async def get_class_group(
        self,
        course_unit_id: str,
        group_number: int,
        fields: Fields = None,
    ) -> ClassGroup:
        """
        Get a group with its course unit, lecturers and participants as objects.

        USOS API: `groups/class_group <https://apps.usos.pwr.edu.pl/developers/api/services/groups/#class_group>`__.

        :param course_unit_id: ID of the course unit.
        :param group_number: The number of the group, unique within the course unit.
        :param fields: The fields you want to get.
        :return: The class group.
        """
        response = await self.connection.post(
            "services/groups/class_group",
            course_unit_id=course_unit_id,
            group_number=group_number,
            fields=fields,
        )
        return ClassGroup.model_validate(response)

    async def get_common_groups(
        self,
        user_id: str | int,
        fields: Fields = None,
    ) -> list[CommonGroup]:
        """
        Get the groups that the current user shares with another user.

        USOS API: `groups/common_groups <https://apps.usos.pwr.edu.pl/developers/api/services/groups/#common_groups>`__, scopes: ``studies``.

        :param user_id: ID of the user.
        :param fields: The fields you want to get.
        :return: The common groups.
        """
        response = await self.connection.post(
            "services/groups/common_groups",
            user_id=user_id,
            fields=fields
            or "group[course_unit_id|group_number|course_name|term_id]|my_role|his_role",
        )
        return [CommonGroup.model_validate(item) for item in response]

    async def is_participant(
        self,
        course_unit_id: int,
        group_number: int,
    ) -> bool:
        """
        Check if the current user takes part in a group.

        USOS API: `groups/is_participant <https://apps.usos.pwr.edu.pl/developers/api/services/groups/#is_participant>`__.

        :param course_unit_id: ID of the course unit.
        :param group_number: The number of the group, unique within the course unit.
        :return: True or False.
        """
        response: bool = await self.connection.post(
            "services/groups/is_participant",
            course_unit_id=course_unit_id,
            group_number=group_number,
        )
        return response

    async def is_lecturer(
        self,
        course_unit_id: int,
        group_number: int,
        user_id: str | int | None = None,
    ) -> bool:
        """
        Check if a user is a lecturer of a group.

        USOS API: `groups/is_lecturer <https://apps.usos.pwr.edu.pl/developers/api/services/groups/#is_lecturer>`__.

        :param course_unit_id: ID of the course unit.
        :param group_number: The number of the group, unique within the course unit.
        :param user_id: ID of the user; the current user if left out.
        :return: True or False.
        """
        response: bool = await self.connection.post(
            "services/groups/is_lecturer",
            course_unit_id=course_unit_id,
            group_number=group_number,
            user_id=user_id,
        )
        return response
