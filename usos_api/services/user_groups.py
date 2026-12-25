from ..models import CustomGroup, PrimaryGroup
from .base import Fields, Service


class UserGroupService(Service):
    """
    Groups of people: those that USOS makes itself and those that users make for their e-mails.
    """

    async def get_primary_groups_of_user(
        self,
        access: str | None = None,
        fields: Fields = None,
    ) -> list[PrimaryGroup]:
        """
        Get the groups of people that the current user has access to.

        USOS API: `prgroups/user <https://apps.usos.pwr.edu.pl/developers/api/services/prgroups/#user>`__, scopes: ``studies``.

        :param access: Only groups with this access: ``full`` or ``partial``; full if left out.
        :param fields: The fields you want to get.
        :return: The primary groups.
        """
        response = await self.connection.post(
            "services/prgroups/user", access=access, fields=fields
        )
        return [PrimaryGroup.model_validate(item) for item in response]

    async def get_administered_primary_groups(
        self,
        fields: Fields = None,
    ) -> list[PrimaryGroup]:
        """
        Get the groups of people that the current user administers.

        USOS API: `prgroups/admin <https://apps.usos.pwr.edu.pl/developers/api/services/prgroups/#admin>`__, scopes: ``studies``.

        :param fields: The fields you want to get.
        :return: The primary groups.
        """
        response = await self.connection.post("services/prgroups/admin", fields=fields)
        return [PrimaryGroup.model_validate(item) for item in response]

    async def get_primary_group(
        self,
        primary_group_id: str,
        fields: Fields = None,
    ) -> PrimaryGroup:
        """
        Get a group of people made by USOS.

        USOS API: `prgroups/primary_group <https://apps.usos.pwr.edu.pl/developers/api/services/prgroups/#primary_group>`__, scopes: ``studies``.

        :param primary_group_id: ID of the group.
        :param fields: The fields you want to get.
        :return: The primary group.
        """
        response = await self.connection.post(
            "services/prgroups/primary_group",
            primary_group_id=primary_group_id,
            fields=fields,
        )
        return PrimaryGroup.model_validate(response)

    async def get_primary_groups(
        self,
        primary_group_ids: list[str],
        fields: Fields = None,
    ) -> dict[str, PrimaryGroup]:
        """
        Get several groups of people made by USOS.

        USOS API: `prgroups/primary_groups <https://apps.usos.pwr.edu.pl/developers/api/services/prgroups/#primary_groups>`__, scopes: ``studies``.

        :param primary_group_ids: IDs of the groups.
        :param fields: The fields you want to get.
        :return: The primary groups by ID; those that do not exist are left out.
        """
        response = await self.connection.post(
            "services/prgroups/primary_groups",
            primary_group_ids=primary_group_ids,
            fields=fields,
        )
        return {
            key: PrimaryGroup.model_validate(value)
            for key, value in response.items()
            if value is not None
        }

    async def get_custom_groups_of_user(
        self,
        fields: Fields = None,
    ) -> list[CustomGroup]:
        """
        Get the groups that the current user has made.

        USOS API: `csgroups/user <https://apps.usos.pwr.edu.pl/developers/api/services/csgroups/#user>`__, scopes: ``mailclient``, ``studies``.

        :param fields: The fields you want to get.
        :return: The custom groups.
        """
        response = await self.connection.post("services/csgroups/user", fields=fields)
        return [CustomGroup.model_validate(item) for item in response]

    async def get_custom_group(
        self,
        custom_group_id: str,
        fields: Fields = None,
    ) -> CustomGroup:
        """
        Get a group that the current user has made.

        USOS API: `csgroups/custom_group <https://apps.usos.pwr.edu.pl/developers/api/services/csgroups/#custom_group>`__, scopes: ``mailclient``, ``studies``.

        :param custom_group_id: ID of the custom group.
        :param fields: The fields you want to get.
        :return: The custom group.
        """
        response = await self.connection.post(
            "services/csgroups/custom_group",
            custom_group_id=custom_group_id,
            fields=fields,
        )
        return CustomGroup.model_validate(response)

    async def get_custom_groups(
        self,
        custom_group_ids: list[str],
        fields: Fields = None,
    ) -> dict[str, CustomGroup]:
        """
        Get several groups that the current user has made.

        USOS API: `csgroups/custom_groups <https://apps.usos.pwr.edu.pl/developers/api/services/csgroups/#custom_groups>`__, scopes: ``mailclient``, ``studies``.

        :param custom_group_ids: IDs of the custom groups.
        :param fields: The fields you want to get.
        :return: The custom groups by ID; those that do not exist are left out.
        """
        response = await self.connection.post(
            "services/csgroups/custom_groups",
            custom_group_ids=custom_group_ids,
            fields=fields,
        )
        return {
            key: CustomGroup.model_validate(value)
            for key, value in response.items()
            if value is not None
        }

    async def create_custom_group(
        self,
        name: str,
        primary_group_ids: list[str] | None = None,
        custom_group_ids: list[str] | None = None,
        user_ids: list[str] | list[int] | None = None,
        emails: list[str] | None = None,
        strict: bool | None = None,
    ) -> str:
        """
        Make a group of people.

        USOS API: `csgroups/create <https://apps.usos.pwr.edu.pl/developers/api/services/csgroups/#create>`__, scopes: ``mailclient``, ``studies``.

        :param name: The name of the group, at most 100 characters.
        :param primary_group_ids: IDs of primary groups that belong to it.
        :param custom_group_ids: IDs of other custom groups that belong to it.
        :param user_ids: IDs of users that belong to it.
        :param emails: E-mail addresses that belong to it.
        :param strict: False to leave out people and groups that do not exist, instead of an error.
        :return: ID of the new group.
        """
        response = await self.connection.post(
            "services/csgroups/create",
            name=name,
            primary_group_ids=primary_group_ids,
            custom_group_ids=custom_group_ids,
            user_ids=user_ids,
            emails=emails,
            strict=strict,
        )
        return str(response["custom_group_id"])

    async def update_custom_group(
        self,
        custom_group_id: str,
        name: str | None = None,
        primary_group_ids: list[str] | None = None,
        custom_group_ids: list[str] | None = None,
        user_ids: list[str] | list[int] | None = None,
        emails: list[str] | None = None,
        strict: bool | None = None,
    ) -> None:
        """
        Change a group of people. What is left out stays as it is; a new list replaces the old one.

        USOS API: `csgroups/update <https://apps.usos.pwr.edu.pl/developers/api/services/csgroups/#update>`__, scopes: ``mailclient``, ``studies``.

        :param custom_group_id: ID of the group to change.
        :param name: The name of the group, at most 100 characters.
        :param primary_group_ids: IDs of primary groups that belong to it.
        :param custom_group_ids: IDs of other custom groups that belong to it.
        :param user_ids: IDs of users that belong to it.
        :param emails: E-mail addresses that belong to it.
        :param strict: False to leave out people and groups that do not exist, instead of an error.
        """
        await self.connection.post(
            "services/csgroups/update",
            custom_group_id=custom_group_id,
            name=name,
            primary_group_ids=primary_group_ids,
            custom_group_ids=custom_group_ids,
            user_ids=user_ids,
            emails=emails,
            strict=strict,
        )

    async def delete_custom_groups(
        self,
        custom_group_ids: list[str],
    ) -> list[str]:
        """
        Delete groups of people.

        USOS API: `csgroups/delete <https://apps.usos.pwr.edu.pl/developers/api/services/csgroups/#delete>`__, scopes: ``mailclient``, ``studies``.

        :param custom_group_ids: IDs of the custom groups.
        :return: IDs of the groups that were deleted.
        """
        response = await self.connection.post(
            "services/csgroups/delete", custom_group_ids=custom_group_ids
        )
        return [str(group_id) for group_id in response["matched"]]
