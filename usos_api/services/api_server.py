import re
from datetime import datetime

from usos_api.installation import Installation
from usos_api.models.consumer import Consumer

from .base import Service


class APIServerService(Service):
    """
    A service for APIServer-related operations.
    """

    async def get_consumer_info(self, fields: list[str] | None = None) -> Consumer:
        """
        Get information on the Consumer.

        USOS API: `apisrv/consumer <https://apps.usos.pwr.edu.pl/developers/api/services/apisrv/#consumer>`__.

        :param fields: The fields to include in the response.
        :return: A dictionary of fields you have asked for.
        """
        if not fields:
            fields = [
                "name",
                "url",
                "email",
                "date_registered",
                "administrative_methods",
                "token_scopes",
            ]
        response = await self.connection.post("services/apisrv/consumer", fields=fields)
        return Consumer.model_validate(response)

    async def get_server_time(
        self,
    ) -> datetime:
        """
        Get the local time of the server.

        USOS API: `apisrv/now <https://apps.usos.pwr.edu.pl/developers/api/services/apisrv/#now>`__.

        :return: The time, without a time zone.
        """
        response = await self.connection.post("services/apisrv/now")
        return datetime.fromisoformat(response)

    async def get_installations(self) -> list[Installation]:
        """
        Get the public USOS API servers of all universities. Each server has a list of its own: in December
        2026 Warsaw listed 82 servers and Wrocław 54. Ask a server that is kept up to date.

        The servers write their addresses with ``http://``. You get them with ``https://``, ready for a client:
        ``USOSClient(installation, consumer_key, consumer_secret)``.

        USOS API: `apisrv/installations <https://apps.usos.pwr.edu.pl/developers/api/services/apisrv/#installations>`__.

        :return: The servers with their names and versions, without the lists of their methods.
        """
        response = await self.connection.post("services/apisrv/installations")
        return [
            Installation(
                base_url=re.sub("^http:", "https:", server["base_url"]),
                name=server["institution_name"]["en"]
                or server["institution_name"]["pl"],
                version=server["version"],
            )
            for server in response
        ]
