from ..models import (
    CaseAddress,
    CaseCategory,
    InstitutionalAddress,
    MailingStatus,
    Message,
    MessageAttachment,
    MessageRecipient,
    RecipientsGroup,
)
from .base import Fields, Service


class MailService(Service):
    """
    E-mails written in USOSmail by the current user. Received e-mails are not in USOS.
    """

    async def get_user_messages(
        self,
        status: list[str] | None = None,
        fields: Fields = None,
    ) -> list[Message]:
        """
        Get the messages of the current user.

        USOS API: `mailclient/user <https://apps.usos.pwr.edu.pl/developers/api/services/mailclient/#user>`__, scopes: ``mailclient``.

        :param status: Only messages with these states: ``draft``, ``pending``, ``sent``, ``error``.
        :param fields: The fields you want to get.
        :return: The messages.
        """
        response = await self.connection.post(
            "services/mailclient/user", status=status, fields=fields
        )
        return [Message.model_validate(item) for item in response]

    async def get_message(
        self,
        message_id: str,
        fields: Fields = None,
    ) -> Message:
        """
        Get a message.

        USOS API: `mailclient/message <https://apps.usos.pwr.edu.pl/developers/api/services/mailclient/#message>`__, scopes: ``mailclient``.

        :param message_id: ID of the message.
        :param fields: The fields you want to get.
        :return: The message.
        """
        response = await self.connection.post(
            "services/mailclient/message", message_id=message_id, fields=fields
        )
        return Message.model_validate(response)

    async def get_messages(
        self,
        message_ids: list[str],
        fields: Fields = None,
    ) -> dict[str, Message]:
        """
        Get several messages.

        USOS API: `mailclient/messages <https://apps.usos.pwr.edu.pl/developers/api/services/mailclient/#messages>`__, scopes: ``mailclient``.

        :param message_ids: IDs of the messages.
        :param fields: The fields you want to get.
        :return: The messages by ID; those that do not exist are left out.
        """
        response = await self.connection.post(
            "services/mailclient/messages", message_ids=message_ids, fields=fields
        )
        return {
            key: Message.model_validate(value)
            for key, value in response.items()
            if value is not None
        }

    async def create_and_send_message(
        self,
        subject: str,
        content: str,
        lang: str | None = None,
        primary_group_ids: list[str] | None = None,
        custom_group_ids: list[str] | None = None,
        user_ids: list[str] | list[int] | None = None,
        emails: list[str] | None = None,
        send_summary: bool | None = None,
        send_to_myself: bool | None = None,
        content_format: str | None = None,
    ) -> str:
        """
        Write a message and send it at once.

        USOS API: `mailclient/create_and_send_message <https://apps.usos.pwr.edu.pl/developers/api/services/mailclient/#create_and_send_message>`__, scopes: ``mailclient``.

        :param subject: The subject, at most 200 characters.
        :param content: The text, at most 15,000 characters.
        :param lang: The language of what USOS adds to the message, ``pl`` or ``en``; Polish if left out.
        :param primary_group_ids: IDs of primary groups that get the message.
        :param custom_group_ids: IDs of custom groups that get the message.
        :param user_ids: IDs of users that get the message.
        :param emails: E-mail addresses that get the message.
        :param send_summary: Send a report to the author afterwards.
        :param send_to_myself: Send a copy to the author.
        :param content_format: The format of the text, ``plain`` or ``html``.
        :return: ID of the message.
        """
        response = await self.connection.post(
            "services/mailclient/create_and_send_message",
            subject=subject,
            content=content,
            lang=lang,
            primary_group_ids=primary_group_ids,
            custom_group_ids=custom_group_ids,
            user_ids=user_ids,
            emails=emails,
            send_summary=send_summary,
            send_to_myself=send_to_myself,
            content_format=content_format,
        )
        return str(response["message_id"])

    async def create_message(
        self,
        subject: str | None = None,
        from_inst_address_id: str | None = None,
        content: str | None = None,
        content_format: str | None = None,
        send_summary: bool | None = None,
        send_to_myself: bool | None = None,
        attachments_lifetime: int | None = None,
    ) -> str:
        """
        Write the draft of a message. Choose the recipients with :meth:`update_recipients_group`, then send it with :meth:`send_message`.

        USOS API: `mailclient/create_message <https://apps.usos.pwr.edu.pl/developers/api/services/mailclient/#create_message>`__, scopes: ``mailclient``.

        :param subject: The subject, at most 200 characters.
        :param from_inst_address_id: ID of the institutional address to send from; the author's own address if left out.
        :param content: The text, at most 15,000 characters.
        :param content_format: The format of the text, ``plain`` or ``html``.
        :param send_summary: Send a report to the author afterwards.
        :param send_to_myself: Send a copy to the author.
        :param attachments_lifetime: How many days the attachments can be downloaded; 14 if left out.
        :return: ID of the message.
        """
        response = await self.connection.post(
            "services/mailclient/create_message",
            subject=subject,
            from_inst_address_id=from_inst_address_id,
            content=content,
            content_format=content_format,
            send_summary=send_summary,
            send_to_myself=send_to_myself,
            attachments_lifetime=attachments_lifetime,
        )
        return str(response["message_id"])

    async def update_message(
        self,
        message_id: str,
        subject: str | None = None,
        from_inst_address_id: str | None = None,
        content: str | None = None,
        content_format: str | None = None,
        send_summary: bool | None = None,
        send_to_myself: bool | None = None,
        attachments_lifetime: int | None = None,
    ) -> None:
        """
        Change the draft of a message. What is left out stays as it is.

        USOS API: `mailclient/update_message <https://apps.usos.pwr.edu.pl/developers/api/services/mailclient/#update_message>`__, scopes: ``mailclient``.

        :param message_id: ID of the message.
        :param subject: The subject, at most 200 characters.
        :param from_inst_address_id: ID of the institutional address to send from.
        :param content: The text, at most 15,000 characters.
        :param content_format: The format of the text, ``plain`` or ``html``.
        :param send_summary: Send a report to the author afterwards.
        :param send_to_myself: Send a copy to the author.
        :param attachments_lifetime: How many days the attachments can be downloaded.
        """
        await self.connection.post(
            "services/mailclient/update_message",
            message_id=message_id,
            subject=subject,
            from_inst_address_id=from_inst_address_id,
            content=content,
            content_format=content_format,
            send_summary=send_summary,
            send_to_myself=send_to_myself,
            attachments_lifetime=attachments_lifetime,
        )

    async def copy_message(
        self,
        message_id: str,
    ) -> str:
        """
        Make a copy of a message.

        USOS API: `mailclient/copy_message <https://apps.usos.pwr.edu.pl/developers/api/services/mailclient/#copy_message>`__, scopes: ``mailclient``.

        :param message_id: ID of the message.
        :return: ID of the copy.
        """
        response = await self.connection.post(
            "services/mailclient/copy_message", message_id=message_id
        )
        return str(response["message_id"])

    async def send_message(
        self,
        message_id: str,
        lang: str | None = None,
    ) -> None:
        """
        Send a message.

        USOS API: `mailclient/send_message <https://apps.usos.pwr.edu.pl/developers/api/services/mailclient/#send_message>`__, scopes: ``mailclient``.

        :param message_id: ID of the message.
        :param lang: The language of what USOS adds to the message, ``pl`` or ``en``; Polish if left out.
        """
        await self.connection.post(
            "services/mailclient/send_message", message_id=message_id, lang=lang
        )

    async def retry_send_message(
        self,
        message_id: str,
        lang: str | None = None,
    ) -> None:
        """
        Send a message again to those who did not get it because of an error.

        USOS API: `mailclient/retry_send_message <https://apps.usos.pwr.edu.pl/developers/api/services/mailclient/#retry_send_message>`__, scopes: ``mailclient``.

        :param message_id: ID of the message.
        :param lang: The language of what USOS adds to the message, ``pl`` or ``en``; Polish if left out.
        """
        await self.connection.post(
            "services/mailclient/retry_send_message", message_id=message_id, lang=lang
        )

    async def delete_messages(
        self,
        message_ids: list[str],
    ) -> list[str]:
        """
        Delete messages.

        USOS API: `mailclient/delete_messages <https://apps.usos.pwr.edu.pl/developers/api/services/mailclient/#delete_messages>`__, scopes: ``mailclient``.

        :param message_ids: IDs of the messages.
        :return: IDs of the messages that were deleted.
        """
        response = await self.connection.post(
            "services/mailclient/delete_messages", message_ids=message_ids
        )
        return [str(matched_id) for matched_id in response["matched"]]

    async def get_recipients_group(
        self,
        message_id: str,
        fields: Fields = None,
    ) -> RecipientsGroup:
        """
        Get the people and groups that a message is written to.

        USOS API: `mailclient/recipients_group <https://apps.usos.pwr.edu.pl/developers/api/services/mailclient/#recipients_group>`__, scopes: ``mailclient``.

        :param message_id: ID of the message.
        :param fields: The fields you want to get.
        :return: The recipients group.
        """
        response = await self.connection.post(
            "services/mailclient/recipients_group",
            message_id=message_id,
            fields=fields or "primary_groups|custom_groups|users|emails",
        )
        return RecipientsGroup.model_validate(response)

    async def update_recipients_group(
        self,
        message_id: str,
        primary_group_ids: list[str] | None = None,
        custom_group_ids: list[str] | None = None,
        user_ids: list[str] | list[int] | None = None,
        emails: list[str] | None = None,
        strict: bool | None = None,
    ) -> None:
        """
        Choose who gets a message. What is left out stays as it is; a new list replaces the old one.

        USOS API: `mailclient/update_recipients_group <https://apps.usos.pwr.edu.pl/developers/api/services/mailclient/#update_recipients_group>`__, scopes: ``mailclient``.

        :param message_id: ID of the message.
        :param primary_group_ids: IDs of primary groups that get the message.
        :param custom_group_ids: IDs of custom groups that get the message.
        :param user_ids: IDs of users that get the message.
        :param emails: E-mail addresses that get the message.
        :param strict: False to leave out people and groups that do not exist, instead of an error.
        """
        await self.connection.post(
            "services/mailclient/update_recipients_group",
            message_id=message_id,
            primary_group_ids=primary_group_ids,
            custom_group_ids=custom_group_ids,
            user_ids=user_ids,
            emails=emails,
            strict=strict,
        )

    async def refresh_recipients(
        self,
        message_id: str,
        email_source: str | None = None,
    ) -> None:
        """
        Make the list of recipients of a message again from its groups.

        USOS API: `mailclient/refresh_recipients <https://apps.usos.pwr.edu.pl/developers/api/services/mailclient/#refresh_recipients>`__, scopes: ``mailclient``.

        :param message_id: ID of the message.
        :param email_source: Which addresses of the users to use: ``primary_only``, ``alt_only``, ``primary_preferred`` or ``alt_preferred``; primary_only if left out.
        """
        await self.connection.post(
            "services/mailclient/refresh_recipients",
            message_id=message_id,
            email_source=email_source,
        )

    async def get_recipients(
        self,
        message_id: str,
        fields: Fields = None,
    ) -> list[MessageRecipient]:
        """
        Get the recipients of a message one by one, with the state of the sending.

        USOS API: `mailclient/recipients <https://apps.usos.pwr.edu.pl/developers/api/services/mailclient/#recipients>`__, scopes: ``mailclient``.

        :param message_id: ID of the message.
        :param fields: The fields you want to get.
        :return: The message recipients.
        """
        response = await self.connection.post(
            "services/mailclient/recipients",
            message_id=message_id,
            fields=fields or "email|user|status",
        )
        return [MessageRecipient.model_validate(item) for item in response]

    async def get_recipients_limit(
        self,
    ) -> int | None:
        """
        Get the highest allowed number of recipients of a message.

        USOS API: `mailclient/message_address_limit <https://apps.usos.pwr.edu.pl/developers/api/services/mailclient/#message_address_limit>`__, scopes: ``mailclient``.

        :return: The number, or None if there is no limit.
        """
        response = await self.connection.post(
            "services/mailclient/message_address_limit"
        )
        limit: int | None = response["limit"]
        return limit

    async def get_attachment(
        self,
        attachment_id: str,
        fields: Fields = None,
    ) -> MessageAttachment:
        """
        Get what is known about an attachment.

        USOS API: `mailclient/attachment <https://apps.usos.pwr.edu.pl/developers/api/services/mailclient/#attachment>`__, scopes: ``mailclient``.

        :param attachment_id: ID of the attachment.
        :param fields: The fields you want to get.
        :return: The message attachment.
        """
        response = await self.connection.post(
            "services/mailclient/attachment", attachment_id=attachment_id, fields=fields
        )
        return MessageAttachment.model_validate(response)

    async def get_attachments(
        self,
        attachment_ids: list[str],
        fields: Fields = None,
    ) -> dict[str, MessageAttachment]:
        """
        Get what is known about several attachments.

        USOS API: `mailclient/attachments <https://apps.usos.pwr.edu.pl/developers/api/services/mailclient/#attachments>`__, scopes: ``mailclient``.

        :param attachment_ids: IDs of the attachments.
        :param fields: The fields you want to get.
        :return: The message attachments by ID; those that do not exist are left out.
        """
        response = await self.connection.post(
            "services/mailclient/attachments",
            attachment_ids=attachment_ids,
            fields=fields,
        )
        return {
            key: MessageAttachment.model_validate(value)
            for key, value in response.items()
            if value is not None
        }

    async def update_attachment(
        self,
        attachment_id: str,
        description: str,
    ) -> None:
        """
        Change the description of an attachment.

        USOS API: `mailclient/update_attachment <https://apps.usos.pwr.edu.pl/developers/api/services/mailclient/#update_attachment>`__, scopes: ``mailclient``.

        :param attachment_id: ID of the attachment.
        :param description: A description of the file, at most 200 characters.
        """
        await self.connection.post(
            "services/mailclient/update_attachment",
            attachment_id=attachment_id,
            description=description,
        )

    async def delete_attachments(
        self,
        attachment_ids: list[str],
    ) -> list[str]:
        """
        Delete attachments.

        USOS API: `mailclient/delete_attachments <https://apps.usos.pwr.edu.pl/developers/api/services/mailclient/#delete_attachments>`__, scopes: ``mailclient``.

        :param attachment_ids: IDs of the attachments.
        :return: IDs of the attachments that were deleted.
        """
        response = await self.connection.post(
            "services/mailclient/delete_attachments", attachment_ids=attachment_ids
        )
        return [str(matched_id) for matched_id in response["matched"]]

    async def get_institutional_address(
        self,
        address_id: str,
        fields: Fields = None,
    ) -> InstitutionalAddress:
        """
        Get an institutional address, from which several people can write.

        USOS API: `instaddr/inst_address <https://apps.usos.pwr.edu.pl/developers/api/services/instaddr/#inst_address>`__, scopes: ``mailclient``.

        :param address_id: ID of the address.
        :param fields: The fields you want to get.
        :return: The address.
        """
        response = await self.connection.post(
            "services/instaddr/inst_address", inst_address_id=address_id, fields=fields
        )
        return InstitutionalAddress.model_validate(response)

    async def get_case_addresses(
        self,
        active_only: bool | None = None,
        fields: Fields = None,
    ) -> list[CaseAddress]:
        """
        Get the addresses of the university by the matter in which students write.

        USOS API: `mailclient/cases_categories <https://apps.usos.pwr.edu.pl/developers/api/services/mailclient/#cases_categories>`__, scopes: ``mailclient``.

        :param active_only: Only addresses in use; true if left out.
        :param fields: The fields you want to get.
        :return: The addresses.
        """
        response = await self.connection.post(
            "services/mailclient/cases_categories",
            active_only=active_only,
            fields=fields,
        )
        return [CaseAddress.model_validate(item) for item in response]

    async def get_case_category(
        self,
        category_id: str,
        fields: Fields = None,
    ) -> CaseCategory:
        """
        Get a category of matters in which students write to the university.

        USOS API: `mailclient/case_category <https://apps.usos.pwr.edu.pl/developers/api/services/mailclient/#case_category>`__, scopes: ``mailclient``.

        :param category_id: ID of the category.
        :param fields: The fields you want to get.
        :return: The category.
        """
        response = await self.connection.post(
            "services/mailclient/case_category",
            case_category_id=category_id,
            fields=fields,
        )
        return CaseCategory.model_validate(response)

    async def get_mailing_status(
        self,
    ) -> MailingStatus:
        """
        Get how many e-mails USOS API still has to send.

        USOS API: `mailing/system_status <https://apps.usos.pwr.edu.pl/developers/api/services/mailing/#system_status>`__.

        :return: The state of the queue.
        """
        response = await self.connection.post("services/mailing/system_status")
        return MailingStatus.model_validate(response)

    async def add_attachment(
        self,
        message_id: str,
        content: bytes,
        filename: str,
        content_type: str | None = None,
        description: str | None = None,
    ) -> str:
        """
        Attach a file to the draft of a message.

        USOS API: `mailclient/put_attachment <https://apps.usos.pwr.edu.pl/developers/api/services/mailclient/#put_attachment>`__, scopes: ``mailclient``.

        :param message_id: ID of the message.
        :param content: The content of the file.
        :param filename: The name of the file, at most 100 characters.
        :param content_type: The type of the content, for example ``application/pdf``; the API guesses it if left out.
        :param description: A description of the file, at most 200 characters.
        :return: ID of the attachment.
        """
        response = await self.connection.upload(
            "services/mailclient/put_attachment",
            data=content,
            message_id=message_id,
            filename=filename,
            content_type=content_type,
            description=description,
        )
        return str(response["attachment_id"])
