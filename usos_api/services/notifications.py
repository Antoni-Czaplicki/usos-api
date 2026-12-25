from ..models import EventSubscription, NotificationChannel, Statement
from .base import Fields, Service


class NotificationService(Service):
    """
    Events that the API sends to the server of an application, and messages of the university to its users.
    """

    async def subscribe(
        self,
        event_type: str,
        callback_url: str,
        verify_token: str | None = None,
    ) -> str:
        """
        Let the API send an event to your server, for example each new grade.

        USOS API: `events/subscribe_event <https://apps.usos.pwr.edu.pl/developers/api/services/events/#subscribe_event>`__.

        :param event_type: What to send: ``crstests/user_grade``, ``crstests/user_point`` or ``grades/grade``.
        :param callback_url: The address of your server that gets the events.
        :param verify_token: A text that the API sends back when it checks this address.
        :return: ID of the subscription.
        """
        response = await self.connection.post(
            "services/events/subscribe_event",
            event_type=event_type,
            callback_url=callback_url,
            verify_token=verify_token,
        )
        return str(response["id"])

    async def get_subscriptions(
        self,
        fields: Fields = None,
    ) -> list[EventSubscription]:
        """
        Get the subscriptions of this application.

        USOS API: `events/subscriptions <https://apps.usos.pwr.edu.pl/developers/api/services/events/#subscriptions>`__.

        :param fields: The fields you want to get.
        :return: The event subscriptions.
        """
        response = await self.connection.post(
            "services/events/subscriptions", fields=fields
        )
        return [EventSubscription.model_validate(item) for item in response]

    async def unsubscribe(
        self,
        subscription_id: str | None = None,
        event_type: str | None = None,
        callback_url: str | None = None,
    ) -> None:
        """
        Stop the sending of events. Choose the subscriptions by their ID, event or address.

        USOS API: `events/unsubscribe <https://apps.usos.pwr.edu.pl/developers/api/services/events/#unsubscribe>`__.

        :param subscription_id: Only the subscription with this ID.
        :param event_type: Only subscriptions of this event.
        :param callback_url: Only subscriptions for this address.
        """
        await self.connection.post(
            "services/events/unsubscribe",
            id=subscription_id,
            event_type=event_type,
            callback_url=callback_url,
        )

    async def get_channels_index(
        self,
        fields: Fields = None,
    ) -> list[NotificationChannel]:
        """
        Get all ways to notify users.

        USOS API: `events2/notification_channels_index <https://apps.usos.pwr.edu.pl/developers/api/services/events2/#notification_channels_index>`__.

        :param fields: The fields you want to get.
        :return: The notification channels.
        """
        response = await self.connection.post(
            "services/events2/notification_channels_index", fields=fields
        )
        return [NotificationChannel.model_validate(item) for item in response]

    async def get_statements(
        self,
        fields: Fields = None,
    ) -> list[Statement]:
        """
        Get the messages of the university to the current user.

        USOS API: `events2/personalized_statements <https://apps.usos.pwr.edu.pl/developers/api/services/events2/#personalized_statements>`__.

        :param fields: The fields you want to get.
        :return: The statements.
        """
        response = await self.connection.post(
            "services/events2/personalized_statements", fields=fields
        )
        return [Statement.model_validate(item) for item in response]

    async def get_statement(
        self,
        statement_id: str,
        fields: Fields = None,
    ) -> Statement:
        """
        Get one message of the university.

        USOS API: `events2/statement <https://apps.usos.pwr.edu.pl/developers/api/services/events2/#statement>`__.

        :param statement_id: ID of the statement.
        :param fields: The fields you want to get.
        :return: The statement.
        """
        response = await self.connection.post(
            "services/events2/statement", id=statement_id, fields=fields
        )
        return Statement.model_validate(response)
