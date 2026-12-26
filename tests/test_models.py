import pytest

from usos_api.models import (
    Course,
    CourseUnit,
    EmailAccess,
    EmploymentPosition,
    ExamReport2,
    Faculty,
    GradeValue,
    Registration,
    RegistrationRound,
    Sex,
    Term,
    User,
)


def test_fields_that_failed_or_were_lost_in_0_5_0():
    user = User.model_validate(
        {
            "citizenship": {"id": "PL"},
            "room": {"id": "1", "number": "104B", "building_id": "D-1"},
            "postal_addresses": [
                {"type": "primary", "type_name": {"pl": "Adres stały", "en": "Home"}}
            ],
        }
    )
    assert user.citizenship.id == "PL"
    assert user.room.number == "104B"
    assert user.postal_addresses[0].type_name.en == "Home"

    faculty = {"id": "W04", "name": {"pl": "Wydział", "en": "Faculty"}}
    position = EmploymentPosition.model_validate({"faculty": faculty})
    assert position.faculty.name.en == "Faculty"
    assert Registration.model_validate({"faculty": faculty}).faculty.id == "W04"

    course = Course.model_validate(
        {
            "attributes2": [
                {
                    "name": {"pl": "Kod", "en": "Code"},
                    "values": [{"label": {"pl": "X1", "en": "X1"}}],
                    "value_type": "string",
                }
            ]
        }
    )
    assert course.attributes2[0].values[0].label.pl == "X1"
    assert GradeValue.model_validate({"order_key": 2.5}).order_key == 2.5
    assert ExamReport2.model_validate({"edit_access": True}).edit_access is True


def test_values_that_differ_from_the_reference():
    unit = CourseUnit.model_validate({"profile_url": ["https://usos.example/1"]})
    assert unit.profile_url == "https://usos.example/1"
    assert CourseUnit.model_validate({"profile_url": []}).profile_url is None
    assert Term.model_validate({"order_key": 20261.5}).order_key == 20261.5


@pytest.mark.parametrize("model", [User, Course, Term, Faculty, RegistrationRound])
def test_null_everywhere(model):
    model.model_validate(dict.fromkeys(model.model_fields))


def test_null_lists_of_a_user_are_empty():
    user = User.model_validate({"phone_numbers": None, "student_programmes": None})
    assert user.phone_numbers == []
    assert user.student_programmes == []


def test_unknown_fields_are_ignored():
    term = Term.model_validate({"id": "2026-Z", "new": {"a": 1}})
    assert term.id == "2026-Z"
    assert not hasattr(term, "new")


def test_an_id_sent_as_a_number_becomes_text():
    assert Term.model_validate({"id": 2026}).id == "2026"


def test_unconfirmed_types_keep_other_values():
    user = User.model_validate({"email": ["new"], "last_name": 5})
    assert user.email == ["new"]
    assert user.last_name == "5"


def test_new_values_of_an_enum_are_kept_as_text():
    user = User.model_validate({"sex": "F", "email_access": "no_access"})
    assert user.sex is Sex.FEMALE
    assert user.email_access is EmailAccess.NO_ACCESS
    user = User.model_validate({"sex": "X", "email_access": "new"})
    assert (user.sex, user.email_access) == ("X", "new")


def test_a_term_without_dates_is_not_ongoing():
    assert Term(is_active=True).is_ongoing is False
