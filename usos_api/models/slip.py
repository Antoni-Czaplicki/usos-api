from datetime import datetime
from typing import Optional

from .programme import Faculty, StudentProgramme
from .user import User
from .base import Unconfirmed, USOSModel
from .lang_dict import LangDict


class SlipTrigger(USOSModel):
    """
    Class representing an automatic action that belongs to a question on slips.
    """

    described_by = ("slips/trigger",)

    id: str | None = None
    name: LangDict | None = None
    description_html: LangDict | None = None


class SlipQuestion(USOSModel):
    """
    Class representing a question in a template of slips.
    """

    described_by = ("slips/question",)

    id: str | None = None
    tpl_id: str | None = None
    question: Unconfirmed[str] | None = None
    desc_for_answerers: Unconfirmed[str] | None = None
    answerers: list[User] | None = None
    is_included_by_default: bool | None = None
    can_client_answer: bool | None = None
    can_issuers_answer: bool | None = None
    can_issuers_assign_answerers: bool | None = None
    is_obsolete: bool | None = None
    regexp_cleared: Unconfirmed[str] | None = None
    regexp_rejected: Unconfirmed[str] | None = None
    quick_answers: Unconfirmed[str] | None = None
    can_i_delete: bool | None = None
    why_cant_i_delete: LangDict | None = None
    triggers: list[SlipTrigger] | None = None


class SlipTemplateStats(USOSModel):
    """
    Class representing the numbers of slips that were made from a template.
    """

    described_by = ("slips/template.slips_stats",)

    active: Unconfirmed[int] | None = None
    closed: Unconfirmed[int] | None = None


class SlipTemplate(USOSModel):
    """
    Class representing a template of slips, for example the clearance slip of a faculty.
    """

    described_by = ("slips/template",)

    id: str | None = None
    name: str | None = None
    lang: Unconfirmed[str] | None = None
    desc_for_issuers: Unconfirmed[str] | None = None
    fac: Unconfirmed[Faculty] | None = None
    state: str | None = None
    can_i_issue: bool | None = None
    why_cant_i_issue: LangDict | None = None
    can_i_edit: bool | None = None
    why_cant_i_edit: LangDict | None = None
    can_i_delete: bool | None = None
    why_cant_i_delete: LangDict | None = None
    questions: list[SlipQuestion] | None = None
    slips_stats: SlipTemplateStats | None = None
    connected_tpl_ids: Unconfirmed[list[str]] | None = None
    connected_tpl_ids_deep: Unconfirmed[list[str]] | None = None
    coordinators: list[User] | None = None


class SlipTemplateMatch(SlipTemplate):
    """
    Class representing a template found by a search.
    """

    match: str | None = None


class SlipItem(USOSModel):
    """
    Class representing a question on an issued slip, with its answer.
    """

    described_by = ("slips/slipquestion",)

    id: str | None = None
    slip_id: str | None = None
    slip: Optional["Slip"] = None
    question_id: str | None = None
    question: SlipQuestion | None = None
    extra_answerers: list[User] | None = None
    answerer: User | None = None
    answerer_user_id: Unconfirmed[str] | None = None
    answer: str | None = None
    answer_status: str | None = None
    date_answered: datetime | None = None
    can_i_answer: bool | None = None
    why_cant_i_answer: LangDict | None = None
    can_i_remove_answer: bool | None = None
    why_cant_i_remove_answer: LangDict | None = None
    can_i_change_extra_answerers: bool | None = None
    why_cant_i_change_extra_answerers: LangDict | None = None


class Slip(USOSModel):
    """
    Class representing a slip issued for a user.
    """

    described_by = ("slips/slip",)

    id: str | None = None
    template: Unconfirmed[SlipTemplate] | None = None
    connected_tpls: list[SlipTemplate] | None = None
    issuer: User | None = None
    client: User | None = None
    student_programme: Unconfirmed[StudentProgramme] | None = None
    state: Unconfirmed[str] | None = None
    user_roles: list[str] | None = None
    date_created: datetime | None = None
    date_last_closed: datetime | None = None
    issuers_comment: Unconfirmed[str] | None = None
    can_i_edit: bool | None = None
    why_cant_i_edit: LangDict | None = None
    can_i_delete: bool | None = None
    why_cant_i_delete: LangDict | None = None
    questions: dict[str, list[SlipItem]] | None = None


class SlipUserRole(USOSModel):
    """
    Class representing one role of a user in the module of slips.
    """

    described_by = (
        "slips/user_roles.template_admin",
        "slips/user_roles.issuer",
        "slips/user_roles.answerer",
        "slips/user_roles.client",
    )

    has_role: bool | None = None
    faculties: dict[str, Faculty] | None = None
    is_default_answerer: bool | None = None


class SlipUserRoles(USOSModel):
    """
    Class representing the roles of the current user in the module of slips.
    """

    described_by = ("slips/user_roles",)

    template_admin: SlipUserRole | None = None
    issuer: SlipUserRole | None = None
    answerer: SlipUserRole | None = None
    client: SlipUserRole | None = None
