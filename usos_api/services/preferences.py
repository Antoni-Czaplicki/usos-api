from ..models import Preference
from .base import Fields, Service


class PreferenceService(Service):
    """
    Preferences of the current user in USOS.
    """

    async def get_preference(
        self,
        preference_id: str,
        preferred_types: list[str] | None = None,
        fields: Fields = None,
    ) -> Preference:
        """
        Get a preference or a group of preferences.

        USOS API: `uprefs/preference <https://apps.usos.pwr.edu.pl/developers/api/services/uprefs/#preference>`__.

        :param preference_id: ID of the preference or the group; the reference lists the few that do not change.
        :param preferred_types: The types of preferences that your application can show.
        :param fields: The fields you want to get.
        :return: The preference.
        """
        response = await self.connection.post(
            "services/uprefs/preference",
            upref_id=preference_id,
            preferred_types=preferred_types,
            fields=fields or "id|type|title|summary|enabled|value|list_items|entries",
        )
        return Preference.model_validate(response)

    async def get_preferences(
        self,
        preference_ids: list[str],
        preferred_types: str | None = None,
        fields: Fields = None,
    ) -> dict[str, Preference]:
        """
        Get several preferences.

        USOS API: `uprefs/preferences <https://apps.usos.pwr.edu.pl/developers/api/services/uprefs/#preferences>`__.

        :param preference_ids: IDs of the preferences.
        :param preferred_types: The types of preferences that your application can show.
        :param fields: The fields you want to get.
        :return: The preferences by ID; those that do not exist are left out.
        """
        response = await self.connection.post(
            "services/uprefs/preferences",
            upref_ids=preference_ids,
            preferred_types=preferred_types,
            fields=fields or "id|type|title|summary|enabled|value|list_items|entries",
        )
        return {
            key: Preference.model_validate(value)
            for key, value in response.items()
            if value is not None
        }

    async def change_preference(
        self,
        preference_id: str,
        value: str | bool,
    ) -> None:
        """
        Change a preference.

        USOS API: `uprefs/change_preference <https://apps.usos.pwr.edu.pl/developers/api/services/uprefs/#change_preference>`__, scopes: ``change_all_preferences``.

        :param preference_id: ID of the preference.
        :param value: The new value.
        """
        await self.connection.post(
            "services/uprefs/change_preference", upref_id=preference_id, value=value
        )
