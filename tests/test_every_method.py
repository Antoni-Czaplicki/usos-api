"""Call every function that has its own API method with a made-up answer.

The answer has every field of the model in the form the API uses, so the test shows that
each field can be read. It also shows that the parameters are sent under their right
names. Functions that change the answer are tested in test_services.py.
"""

import inspect
import sys
from datetime import date, datetime
from enum import Enum
from pathlib import Path
from types import NoneType, UnionType
from typing import Annotated, Any, Union, get_args, get_origin, get_type_hints

import pytest
from pydantic import BaseModel

from usos_api.models import CourseEditionGrades

sys.path.insert(0, str(Path(__file__).parents[1] / "scripts"))

import reference  # noqa: E402

METHODS = reference.load()

# Functions whose answer has another form than their result, with that answer.
ANSWERS: dict[str, Any] = {
    "attendance_service.create_attendance_list": {"list_id": 5},
    "attendance_service.create_lists_from_timetable": {"lists_number": 5},
    "file_service.get_content_type": {"content_type": "application/pdf"},
    "housing_service.check_in": {"success": True, "residence_id": 5},
    "mobility_service.cancel_version": 5,
    "mobility_service.create_learning_agreement": 5,
    "mobility_service.create_version": 5,
    "mobility_service.delete_version": 5,
    "slip_service.add_question": {"success": True, "question_id": 5},
    "slip_service.create_template": {"success": True, "tpl_id": 5},
    "slip_service.issue_slip": {"success": True, "slip_id": 5},
    "slip_service.update_question": {"success": True, "question_id": 5},
    "api_server_service.get_server_time": '"2026-10-01 08:15:00.000123"',
    "card_service.order_mobile_card": {"success": True},
    "card_service.revoke_mobile_card": {"success": True},
    "mail_service.copy_message": {"message_id": 5},
    "mail_service.create_and_send_message": {"message_id": 5},
    "mail_service.create_message": {"message_id": 5},
    "mail_service.delete_attachments": {"matched": [5]},
    "mail_service.delete_messages": {"matched": [5]},
    "mail_service.get_recipients_limit": {"limit": 5},
    "notification_service.subscribe": {"id": 5},
    "timetable_service.get_calendar_address": {"webcal_url": "text"},
    "user_group_service.create_custom_group": {"custom_group_id": 5},
    "user_group_service.delete_custom_groups": {"matched": [5]},
    "user_service.can_see_photo": {"can_see_photo": True, "errors": []},
    "user_service.get_photo_visibility": {"desc_for_user": {"pl": "Nikt", "en": "No"}},
}
# Functions that turn a dictionary of objects into a list.
BY_ID = {"course_service.get_courses"}
# Tested in test_services.py or test_requests.py.
ELSEWHERE = {
    "api_documentation_service.get_method_info",
    "api_server_service.get_installations",
    "course_service.get_user_course_editions",
    "grade_service.get_course_edition_grades",
    "grade_service.get_grades_by_terms",
    "group_service.get_group_by_id",
    "group_service.get_groups_by_ids",
    "group_service.get_groups_for_lecturer",
    "group_service.get_groups_for_participant",
    "group_service.get_groups_for_user",
    "mail_service.add_attachment",
    "term_service.get_terms",
    "thesis_service.get_theses_of_users",
    "thesis_service.get_user_theses",
}
CALLS = [call for call in reference.find_calls() if call.where not in ELSEWHERE]


def sample(annotation: Any, depth: int = 0) -> Any:
    """Make up a JSON value for a type."""
    origin, arguments = get_origin(annotation), get_args(annotation)
    if origin is Annotated:
        return sample(arguments[0], depth)
    if origin in (Union, UnionType):
        return sample(next(a for a in arguments if a is not NoneType), depth)
    if origin is list:
        return [sample(arguments[0], depth)]
    if origin is tuple:
        return tuple(sample(argument, depth) for argument in arguments)
    if origin is dict:
        return {"KEY": sample(arguments[1], depth)}
    if inspect.isclass(annotation) and issubclass(annotation, Enum):
        return next(iter(annotation)).value
    if inspect.isclass(annotation) and issubclass(annotation, BaseModel):
        if depth == 3 or annotation is CourseEditionGrades:  # not sent as in the model
            return {}
        return {
            name: sample(field.annotation, depth + 1)
            for name, field in annotation.model_fields.items()
        }
    return {
        str: "text",
        int: 7,
        float: 1.5,
        bool: True,
        date: "2026-10-01",
        datetime: "2026-10-01 08:15:00",
        bytes: "file",
    }.get(annotation, {})


def argument(annotation: Any) -> Any:
    value = sample(annotation)
    return date(2026, 10, 1) if value == "2026-10-01" else value


@pytest.mark.parametrize("call", CALLS, ids=lambda call: call.where)
async def test_function(client, usos, call):
    hints = get_type_hints(call.function, include_extras=True)
    result_type = hints.pop("return")
    if call.where in ANSWERS:
        usos.answer(call.method, ANSWERS[call.where])
    elif call.where in BY_ID:
        usos.answer(call.method, {"KEY": sample(get_args(result_type)[0])})
    else:
        usos.answer(call.method, sample(result_type))

    service, name = call.where.split(".")
    result = await getattr(getattr(client, service), name)(
        **{parameter: argument(hint) for parameter, hint in hints.items()}
    )

    assert usos.last.service == call.method
    assert set(usos.last.params) == set(call.arguments)
    assert all(usos.last.params.values())
    if result_type is NoneType:
        assert result is None
        return
    assert result
    if isinstance(result, dict):
        result = list(result.values())
    for item in result if isinstance(result, list) else [result]:
        if isinstance(item, BaseModel):
            missing = [name for name, value in item if value in (None, [])]
            assert not missing


def test_every_function_is_tested():
    text = "".join(
        file.read_text()
        for file in Path(__file__).parent.glob("test_*.py")
        if file.name != Path(__file__).name
    )
    assert not [name for name in ELSEWHERE if name.split(".")[1] not in text]
