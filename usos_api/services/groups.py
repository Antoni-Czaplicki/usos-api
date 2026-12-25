import warnings

from ..connection import USOSAPIConnection
from ..logger import get_logger
from ..models import Group, Term


def _filter_ongoing_terms(terms: list[Term]) -> list[Term]:
    """
    Filter out terms that are not ongoing.

    :param terms: The terms to filter.
    :return: The ongoing terms.
    """
    return [term for term in terms if term.is_ongoing]


def _deserialize_term(data: dict) -> Term:
    return Term(**data)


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


def _deserialize_group(data: dict, **kwargs) -> Group:
    data.update(kwargs)
    return Group(**data)


class GroupService:
    """
    A service for group-related operations.
    """

    def __init__(self, connection: USOSAPIConnection):
        """
        Initialize the group

        :param connection: The connection to use.
        """
        self.connection = connection
        self.logger = get_logger("GroupService")

    async def get_groups_by_ids(
        self, group_ids: list[tuple[str, str]], fields: list[str] = None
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
            fields = ["course_unit_id", "group_number", "course_name"]
        fields = _with_fields(fields, "course_unit_id", "group_number")
        response = await self.connection.post(
            "services/groups/groups",
            group_ids=[f"({unit_id},{number})" for unit_id, number in group_ids],
            fields=fields,
        )
        return [_deserialize_group(group) for group in response.values() if group]

    async def get_group_by_id(
        self, group_id: str, course_unit_id: str, fields: list[str] = None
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
        return _deserialize_group(response)

    async def get_groups_for_lecturer(
        self,
        user_id: int | None = None,
        active_terms_only: bool = False,
        ongoing_terms_only: bool = False,
        fields: list[str] = None,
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
        if not fields:
            fields = ["course_unit_id", "group_number", "course_name"]
        fields = _with_fields(fields, "term_id")
        if active_terms_only and ongoing_terms_only:
            self.logger.warning(
                "Both active_terms_only and ongoing_terms_only are set to True. It is recommended to use only one of them."
            )
        response = await self.connection.post(
            "services/groups/lecturer",
            user_id=user_id,
            active_terms=active_terms_only,
            fields=fields,
            lang=lang,
        )
        terms = [_deserialize_term(term) for term in response["terms"]]
        if ongoing_terms_only:
            terms = _filter_ongoing_terms(terms)
        term_ids = set(term.id for term in terms)
        return [
            _deserialize_group(group, term_id=term_id)
            for term_id, groups in response["groups"].items()
            if term_id in term_ids
            for group in groups
        ]

    async def get_groups_for_participant(
        self,
        user_id: int | None = None,
        active_terms_only: bool = False,
        ongoing_terms_only: bool = False,
        fields: list[str] = None,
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
        if not fields:
            fields = ["course_unit_id", "group_number", "course_name", "term_id"]
        fields = _with_fields(fields, "term_id")
        if active_terms_only and ongoing_terms_only:
            self.logger.warning(
                "Both active_terms_only and ongoing_terms_only are set to True. It is recommended to use only one of them."
            )
        response = await self.connection.post(
            "services/groups/participant",
            active_terms=active_terms_only,
            fields=fields,
            lang=lang,
        )
        terms = [_deserialize_term(term) for term in response["terms"]]
        if ongoing_terms_only:
            terms = _filter_ongoing_terms(terms)
        term_ids = set(term.id for term in terms)
        return [
            _deserialize_group(group, term_id=term_id)
            for term_id, groups in response["groups"].items()
            if term_id in term_ids
            for group in groups
        ]

    async def get_groups_for_user(
        self,
        user_id: int | None = None,
        active_terms_only: bool = False,
        ongoing_terms_only: bool = False,
        fields: list[str] = None,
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
        if not fields:
            fields = ["course_unit_id", "group_number", "course_name", "term_id"]
        fields = _with_fields(fields, "term_id")
        if active_terms_only and ongoing_terms_only:
            self.logger.warning(
                "Both active_terms_only and ongoing_terms_only are set to True. It is recommended to use only one of them."
            )
        response = await self.connection.post(
            "services/groups/user",
            active_terms=active_terms_only,
            fields=fields,
            lang=lang,
        )
        terms = [_deserialize_term(term) for term in response["terms"]]
        if ongoing_terms_only:
            terms = _filter_ongoing_terms(terms)
        term_ids = set(term.id for term in terms)
        return [
            _deserialize_group(group, term_id=term_id)
            for term_id, groups in response["groups"].items()
            if term_id in term_ids
            for group in groups
        ]
