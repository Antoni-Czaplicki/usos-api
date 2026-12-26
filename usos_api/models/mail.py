from datetime import datetime

from .programme import Faculty
from .user import User
from .user_group import CustomGroup, PrimaryGroup
from .base import USOSModel, Unconfirmed
from .lang_dict import LangDict


class MessageAttachment(USOSModel):
    """
    Class representing a file attached to a message.
    """

    described_by = ("mailclient/attachment",)

    id: str | None = None
    filename: Unconfirmed[str] | None = None
    size: Unconfirmed[int] | None = None
    description: Unconfirmed[str] | None = None
    url: str | None = None


class InstitutionalAddress(USOSModel):
    """
    Class representing an e-mail address of an institution, from which several people can write.
    """

    described_by = ("instaddr/inst_address",)

    id: str | None = None
    name: LangDict | None = None
    email: Unconfirmed[str] | None = None
    faculty: Faculty | None = None
    assigned_users: list[User] | None = None


class Message(USOSModel):
    """
    Class representing an e-mail written in USOSmail.
    """

    described_by = ("mailclient/message",)

    id: str | None = None
    from_inst_address: InstitutionalAddress | None = None
    subject: Unconfirmed[str] | None = None
    status: str | None = None
    date: Unconfirmed[datetime] | None = None
    send_summary: bool | None = None
    send_to_myself: bool | None = None
    content: Unconfirmed[str] | None = None
    content_format: str | None = None
    attachments_lifetime: Unconfirmed[int] | None = None
    recipients_valid: Unconfirmed[bool] | None = None
    recipients_count: Unconfirmed[int] | None = None
    emails_count: Unconfirmed[int] | None = None
    attachments: list[MessageAttachment] | None = None


class MessageRecipient(USOSModel):
    """
    Class representing one recipient of a message.
    """

    described_by = ("mailclient/recipients",)

    email: Unconfirmed[str] | None = None
    user: User | None = None
    status: str | None = None


class RecipientsGroup(USOSModel):
    """
    Class representing the people and groups that a message is written to.
    """

    described_by = ("mailclient/recipients_group",)

    primary_groups: list[PrimaryGroup] | None = None
    custom_groups: list[CustomGroup] | None = None
    users: list[User] | None = None
    emails: list[str] | None = None


class CaseCategory(USOSModel):
    """
    Class representing a category of matters in which students write to the university.
    """

    described_by = ("mailclient/case_category",)

    id: str | None = None
    name: LangDict | None = None
    description: LangDict | None = None


class CaseAddress(USOSModel):
    """
    Class representing an address of the university for one category of matters.
    """

    described_by = ("mailclient/cases_categories",)

    id: str | None = None
    email: Unconfirmed[str] | None = None
    email_description: LangDict | None = None
    is_active: bool | None = None
    faculty: Faculty | None = None
    case_category: CaseCategory | None = None


class MailingStatus(USOSModel):
    """
    Class representing the queue of e-mails that USOS API sends.
    """

    described_by = ("mailing/system_status",)

    total_pending_message_count: Unconfirmed[int] | None = None
    my_pending_message_count: Unconfirmed[int] | None = None
    daemon_running: bool | None = None
