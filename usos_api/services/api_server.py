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
