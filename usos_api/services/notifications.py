from datetime import datetime
from typing import Any
from ..models import (
    DistributionChannel,
    EventChannel,
    EventChannelPreference,
    EventPreference,
    EventSubscription,
    EventType,
    EventTypeSchedule,
    NotificationChannel,
    NotificationSchedule,
    NotifierStatus,
    RegisteredDevice,
    Statement,
)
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

    async def get_notifier_status(
        self,
    ) -> NotifierStatus:
        """
        Get how many events USOS API still has to send to applications.

        USOS API: `events/notifier_status <https://apps.usos.pwr.edu.pl/developers/api/services/events/#notifier_status>`__.

        :return: The state of the queue.
        """
        response = await self.connection.post("services/events/notifier_status")
        return NotifierStatus.model_validate(response)

    async def get_devices(
        self,
        fields: Fields = None,
    ) -> list[RegisteredDevice]:
        """
        Get the devices of the current user that get notifications through Firebase Cloud Messaging.

        USOS API: `events/registered_fcm_tokens <https://apps.usos.pwr.edu.pl/developers/api/services/events/#registered_fcm_tokens>`__.

        :param fields: The fields you want to get.
        :return: The devices.
        """
        response = await self.connection.post(
            "services/events/registered_fcm_tokens", fields=fields
        )
        return [RegisteredDevice.model_validate(item) for item in response]

    async def register_device(
        self,
        token: str,
        instance_id: str | None = None,
        instance_name: str | None = None,
    ) -> None:
        """
        Send the notifications of the current user to a device through Firebase Cloud Messaging.

        USOS API: `events/register_fcm_token <https://apps.usos.pwr.edu.pl/developers/api/services/events/#register_fcm_token>`__.

        :param token: The token of the device from Firebase Cloud Messaging.
        :param instance_id: ID of the installation of the application. A device with the same ID is replaced.
        :param instance_name: A name that the user recognises.
        """
        await self.connection.post(
            "services/events/register_fcm_token",
            fcm_registration_token=token,
            instance_id=instance_id,
            instance_name=instance_name,
        )

    async def send_test_notification(
        self,
        message: str,
    ) -> None:
        """
        Send a notification to all devices of the current user.

        USOS API: `events/test_my_fcm <https://apps.usos.pwr.edu.pl/developers/api/services/events/#test_my_fcm>`__.

        :param message: The text of the notification.
        """
        await self.connection.post("services/events/test_my_fcm", message=message)

    async def search_statements(
        self,
        start: datetime | None = None,
        end: datetime | None = None,
        for_user: bool | None = None,
        fields: Fields = None,
    ) -> list[Statement]:
        """
        Search the messages of the university.

        USOS API: `events2/search_statements <https://apps.usos.pwr.edu.pl/developers/api/services/events2/#search_statements>`__.

        :param start: Only messages that end after this moment.
        :param end: Only messages that start before this moment.
        :param for_user: Only messages to the current user; true if left out.
        :param fields: The fields you want to get.
        :return: The messages.
        """
        response = await self.connection.post(
            "services/events2/search_statements",
            start=start,
            end=end,
            for_user=for_user,
            fields=fields,
        )
        return [Statement.model_validate(item) for item in response]

    async def delete_statement(
        self,
        statement_id: str,
    ) -> None:
        """
        Delete a message of the university.

        USOS API: `events2/delete_statement <https://apps.usos.pwr.edu.pl/developers/api/services/events2/#delete_statement>`__.

        :param statement_id: ID of the message.
        """
        await self.connection.post("services/events2/delete_statement", id=statement_id)

    async def add_recipient(
        self,
        statement_id: str,
        user_id: str,
    ) -> None:
        """
        Add a user to the recipients of a message of the university.

        USOS API: `events2/add_recipient <https://apps.usos.pwr.edu.pl/developers/api/services/events2/#add_recipient>`__, scopes: ``events``.

        :param statement_id: ID of the message.
        :param user_id: ID of the user.
        """
        await self.connection.post(
            "services/events2/add_recipient", statement_id=statement_id, user_id=user_id
        )

    async def delete_recipient(
        self,
        statement_id: str,
        user_id: str,
    ) -> None:
        """
        Remove a user from the recipients of a message of the university.

        USOS API: `events2/delete_recipient <https://apps.usos.pwr.edu.pl/developers/api/services/events2/#delete_recipient>`__, scopes: ``events``.

        :param statement_id: ID of the message.
        :param user_id: ID of the user.
        """
        await self.connection.post(
            "services/events2/delete_recipient",
            statement_id=statement_id,
            user_id=user_id,
        )

    async def get_event_types_index(
        self,
        fields: Fields = None,
    ) -> list[EventType]:
        """
        Get all types of events about which users are notified.

        USOS API: `events2/event_types_index <https://apps.usos.pwr.edu.pl/developers/api/services/events2/#event_types_index>`__.

        :param fields: The fields you want to get.
        :return: The types of events.
        """
        response = await self.connection.post(
            "services/events2/event_types_index", fields=fields
        )
        return [EventType.model_validate(item) for item in response]

    async def get_event_type(
        self,
        event_type_id: str,
        fields: Fields = None,
    ) -> EventType:
        """
        Get a type of events.

        USOS API: `events2/event_type <https://apps.usos.pwr.edu.pl/developers/api/services/events2/#event_type>`__.

        :param event_type_id: ID of the event type.
        :param fields: The fields you want to get.
        :return: The type of events.
        """
        response = await self.connection.post(
            "services/events2/event_type", id=event_type_id, fields=fields
        )
        return EventType.model_validate(response)

    async def get_event_channel(
        self,
        event_type_id: str,
        channel_id: str,
        fields: Fields = None,
    ) -> EventChannel:
        """
        Get the settings of one way of notifying for one type of events.

        USOS API: `events2/event_channel <https://apps.usos.pwr.edu.pl/developers/api/services/events2/#event_channel>`__.

        :param event_type_id: ID of the event type.
        :param channel_id: ID of the channel.
        :param fields: The fields you want to get.
        :return: The settings.
        """
        response = await self.connection.post(
            "services/events2/event_channel",
            event_type_id=event_type_id,
            channel_id=channel_id,
            fields=fields,
        )
        return EventChannel.model_validate(response)

    async def get_distribution_channel(
        self,
        channel_id: str,
        fields: Fields = None,
    ) -> DistributionChannel:
        """
        Get a way of notifying.

        USOS API: `events2/distribution_channel <https://apps.usos.pwr.edu.pl/developers/api/services/events2/#distribution_channel>`__.

        :param channel_id: ID of the channel.
        :param fields: The fields you want to get.
        :return: The way of notifying.
        """
        response = await self.connection.post(
            "services/events2/distribution_channel", id=channel_id, fields=fields
        )
        return DistributionChannel.model_validate(response)

    async def get_schedules_index(
        self,
        fields: Fields = None,
    ) -> list[NotificationSchedule]:
        """
        Get all schedules: how often notifications can be sent.

        USOS API: `events2/notifications_schedule_index <https://apps.usos.pwr.edu.pl/developers/api/services/events2/#notifications_schedule_index>`__.

        :param fields: The fields you want to get.
        :return: The schedules.
        """
        response = await self.connection.post(
            "services/events2/notifications_schedule_index", fields=fields
        )
        return [NotificationSchedule.model_validate(item) for item in response]

    async def get_schedule(
        self,
        schedule_id: str,
        fields: Fields = None,
    ) -> NotificationSchedule:
        """
        Get a schedule.

        USOS API: `events2/notifications_schedule <https://apps.usos.pwr.edu.pl/developers/api/services/events2/#notifications_schedule>`__.

        :param schedule_id: ID of the schedule.
        :param fields: The fields you want to get.
        :return: The schedule.
        """
        response = await self.connection.post(
            "services/events2/notifications_schedule",
            schedule_id=schedule_id,
            fields=fields,
        )
        return NotificationSchedule.model_validate(response)

    async def get_event_type_schedule(
        self,
        event_type_schedule_id: str,
        fields: Fields = None,
    ) -> EventTypeSchedule:
        """
        Get a schedule that can be chosen for a type of events.

        USOS API: `events2/event_type_schedule <https://apps.usos.pwr.edu.pl/developers/api/services/events2/#event_type_schedule>`__.

        :param event_type_schedule_id: ID of the event type schedule.
        :param fields: The fields you want to get.
        :return: The schedule for the type of events.
        """
        response = await self.connection.post(
            "services/events2/event_type_schedule",
            event_type_schedule_id=event_type_schedule_id,
            fields=fields,
        )
        return EventTypeSchedule.model_validate(response)

    async def get_user_preferences(
        self,
        fields: Fields = None,
    ) -> list[EventPreference]:
        """
        Get what the current user has chosen for all types of events.

        USOS API: `events2/user_preferences <https://apps.usos.pwr.edu.pl/developers/api/services/events2/#user_preferences>`__, scopes: ``events``.

        :param fields: The fields you want to get.
        :return: The choices.
        """
        response = await self.connection.post(
            "services/events2/user_preferences", fields=fields
        )
        return [EventPreference.model_validate(item) for item in response]

    async def get_user_preference(
        self,
        event_channel_id: str,
        fields: Fields = None,
    ) -> EventPreference:
        """
        Get what the current user has chosen for a type of events.

        USOS API: `events2/event_preference <https://apps.usos.pwr.edu.pl/developers/api/services/events2/#event_preference>`__, scopes: ``events``.

        :param event_channel_id: ID of the event channel.
        :param fields: The fields you want to get.
        :return: The choice.
        """
        response = await self.connection.post(
            "services/events2/event_preference",
            event_channel_id=event_channel_id,
            fields=fields,
        )
        return EventPreference.model_validate(response)

    async def get_event_channel_preference(
        self,
        event_channel_id: str,
    ) -> EventChannelPreference:
        """
        Get if the current user is notified in one way, and how often.

        USOS API: `events2/event_channel_preference <https://apps.usos.pwr.edu.pl/developers/api/services/events2/#event_channel_preference>`__, scopes: ``events``.

        :param event_channel_id: ID of the event channel.
        :return: The choice.
        """
        response = await self.connection.post(
            "services/events2/event_channel_preference",
            event_channel_id=event_channel_id,
        )
        return EventChannelPreference.model_validate(response)

    async def get_latest_notifications(
        self,
    ) -> list[dict[str, Any]]:
        """
        Get the latest notifications of the current user. The reference does not describe their fields.

        USOS API: `events2/latest_notifications <https://apps.usos.pwr.edu.pl/developers/api/services/events2/#latest_notifications>`__, scopes: ``events``.

        :return: The notifications as they came.
        """
        response = await self.connection.post("services/events2/latest_notifications")
        return list(response)

    async def send_one_time_code(
        self,
    ) -> dict[str, Any]:
        """
        Send a code that can be used once to the current user.

        USOS API: `events2/generate_one_time_code2 <https://apps.usos.pwr.edu.pl/developers/api/services/events2/#generate_one_time_code2>`__.

        :return: The ``id`` of the code and the ``message`` for the user.
        """
        response = await self.connection.post(
            "services/events2/generate_one_time_code2"
        )
        return dict(response)

    async def check_one_time_code(
        self,
        code_id: str,
        code: str,
    ) -> None:
        """
        Check a code that was sent to the current user. A wrong code raises a ``USOSAPIException``.

        USOS API: `events2/validate_one_time_code <https://apps.usos.pwr.edu.pl/developers/api/services/events2/#validate_one_time_code>`__.

        :param code_id: ID from :meth:`send_one_time_code`.
        :param code: The code that the user has typed.
        """
        await self.connection.post(
            "services/events2/validate_one_time_code", id=code_id, code=code
        )
