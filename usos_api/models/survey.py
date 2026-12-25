from datetime import datetime

from .group import Group
from .programme import Faculty, Programme
from .user import User
from .base import Unconfirmed, USOSModel
from .lang_dict import LangDict


class SurveyAnswer(USOSModel):
    """
    Class representing an answer that can be chosen in a survey. The text may contain any HTML: clean it before you show it.
    """

    described_by = ("surveys/survey2.questions.possible_answers",)

    id: str | None = None
    display_text_html: str | None = None


class SurveyQuestion(USOSModel):
    """
    Class representing a question of a survey. The text may contain any HTML: clean it before you show it.
    """

    described_by = ("surveys/survey2.questions",)

    id: str | None = None
    number: str | None = None
    level: int | None = None
    display_text_html: str | None = None
    possible_answers: list[SurveyAnswer] | None = None
    allow_comment: bool | None = None
    comment_length: int | None = None


class Survey(USOSModel):
    """
    Class representing a survey.
    """

    described_by = ("surveys/survey2",)

    id: str | None = None
    survey_type: str | None = None
    name: LangDict | None = None
    headline_html: str | None = None
    start_date: datetime | None = None
    end_date: datetime | None = None
    can_i_fill_out: Unconfirmed[bool] | None = None
    did_i_fill_out: Unconfirmed[bool] | None = None
    group: Group | None = None
    groups_conducted: list[Group] | None = None
    lecturer: User | None = None
    faculty: Unconfirmed[Faculty] | None = None
    programme: Programme | None = None
    filled_out_count: int | None = None
    entitled_count: int | None = None
    can_i_view_results: bool | None = None
    why_cant_i_view_results: LangDict | None = None
    questions: list[SurveyQuestion] | None = None
    has_final_comment: bool | None = None
