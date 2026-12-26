import json
from datetime import date, datetime

import pytest

from usos_api import USOSAPIException

TERM = {
    "id": "2026/27-Z",
    "name": {"pl": "Semestr zimowy", "en": "Winter semester"},
    "start_date": "2026-10-01",
    "end_date": "2027-02-04",
    "finish_date": "2027-03-01",
    "is_active": True,
}


async def test_group_by_id(client, usos, capsys):
    usos.answer(
        "services/groups/group",
        {
            "course_unit_id": "72255",
            "group_number": 1,
            "course_name": {"pl": "Analiza", "en": "Calculus"},
            "participants": [{"id": "1", "first_name": "Ada", "last_name": "Nowak"}],
        },
    )
    group = await client.group_service.get_group_by_id("1", "72255")
    assert group.course_name.en == "Calculus"
    assert group.participants[0].first_name == "Ada"
    assert usos.last.params["group_number"] == "1"
    assert capsys.readouterr().out == ""  # participants must not be printed


async def test_groups_by_ids(client, usos):
    usos.answer(
        "services/groups/groups",
        {
            "(72255,1)": {"course_unit_id": "72255", "group_number": 1},
            "(72255,99)": None,
        },
    )
    fields = ["course_name"]
    groups = await client.group_service.get_groups_by_ids(
        [("72255", "1"), ("72255", "99")], fields
    )
    assert usos.last.params["group_ids"] == "(72255,1)|(72255,99)"
    assert [group.group_number for group in groups] == [1]
    assert fields == ["course_name"]  # the caller's list stays as it was


@pytest.mark.parametrize(
    "function",
    ["get_groups_for_participant", "get_groups_for_lecturer", "get_groups_for_user"],
)
async def test_groups_of_a_person(client, usos, function):
    who = function.removeprefix("get_groups_for_")
    usos.answer(
        f"services/groups/{who}",
        {
            "groups": {TERM["id"]: [{"course_unit_id": "72255", "group_number": 1}]},
            "terms": [TERM],
        },
    )
    get_groups = getattr(client.group_service, function)
    fields = ["course_name"]
    groups = await get_groups(active_terms_only=True, fields=fields)
    assert usos.last.params["active_terms"] == "true"
    assert usos.last.params["fields"] == "course_name|term_id"
    assert groups[0].term_id == TERM["id"]
    assert fields == ["course_name"]


async def test_terms_that_do_not_exist_are_left_out(client, usos):
    usos.answer("services/terms/terms", {TERM["id"]: TERM, "NOPE": None})
    terms = await client.term_service.get_terms([TERM["id"], "NOPE"])
    assert [term.id for term in terms] == [TERM["id"]]


async def test_nothing_is_requested_for_an_empty_list(client, usos):
    assert await client.term_service.get_terms([]) == []
    assert await client.grade_service.get_grades_by_terms([]) == {}
    assert usos.calls == []


async def test_user_that_does_not_exist(client, usos):
    usos.answer("services/users/user", None)
    with pytest.raises(USOSAPIException, match="does not exist"):
        await client.user_service.get_user(1)


async def test_course_editions_with_attributes(client, usos):
    usos.answer(
        "services/courses/user",
        {
            "course_editions": {
                TERM["id"]: [
                    {
                        "course_id": "MAT-1",
                        "attributes": [
                            {
                                "name": {"pl": "Forma", "en": "Form"},
                                "values": [{"pl": "zdalnie", "en": "remote"}],
                            }
                        ],
                    }
                ]
            },
            "terms": [TERM],
        },
    )
    [edition] = await client.course_service.get_user_course_editions()
    assert edition.attributes[0].name.en == "Form"
    assert edition.attributes[0].values[0].en == "remote"


async def test_grades_with_gaps(client, usos):
    grade = {"value_symbol": "4,5", "passes": True, "exam_id": 1}
    usos.answer(
        "services/grades/terms2",
        {
            TERM["id"]: {
                "MAT-1": {
                    "course_grades": [{"1": grade, "2": None}],
                    "course_units_grades": {"72255": [{"1": grade}]},
                },
                "WF-1": {"course_grades": None, "course_units_grades": None},
            },
            "NOPE": None,
        },
    )
    grades = await client.grade_service.get_grades_by_terms([TERM["id"], "NOPE"])
    assert grades["NOPE"] == {}
    courses = grades[TERM["id"]]
    assert [g.value for g in courses["MAT-1"]["course_grades"]] == [4.5]
    assert courses["MAT-1"]["course_units_grades"]["72255"]["1"].value == 4.5
    assert courses["WF-1"] == {"course_grades": [], "course_units_grades": {}}


async def test_grades_of_a_course_edition(client, usos):
    lecture, lab = {"value_symbol": "4,5"}, {"value_symbol": "5"}
    usos.answer(
        "services/grades/course_edition2",
        {
            "course_grades": [{"1": None, "2": lecture}],
            "course_units_grades": {"10": [{"1": lecture}, {"1": lab}], "11": None},
        },
    )

    grades = await client.grade_service.get_course_edition_grades("ALG", "2026Z")

    assert [grade.value for grade in grades.course_grades] == [4.5]
    # Both exam reports have a first session, and neither grade is lost
    assert [grade.value for grade in grades.course_units_grades["10"]] == [4.5, 5]
    assert grades.course_units_grades["11"] == []


async def test_course_edition_with_grades(client, usos):
    grade = {"value_symbol": "4,5", "exam_id": 1, "exam_session_number": 1}
    usos.answer(
        "services/courses/course_edition",
        {
            "course_id": "ALG",
            "grades": {
                "course_grades": {"1": grade, "2": None},
                "course_units_grades": {"10": {"1": grade}, "11": None},
            },
        },
    )

    edition = await client.course_service.get_course_edition(
        "ALG", "2026Z", fields=["course_id", "grades"]
    )

    assert [grade.value for grade in edition.grades.course_grades] == [4.5]
    units = edition.grades.course_units_grades
    assert [grade.value for grade in units["10"]] == [4.5]
    assert units["11"] == []


async def test_payment_with_a_type_that_is_an_object(client, usos):
    name = {"pl": "nazwa", "en": ""}
    payment = {"id": "7", "type": {"id": "", "description": name}}
    usos.answer("services/payments/user_payments", [payment])

    [payment] = await client.payment_service.get_user_payments()

    assert payment.type.description.pl == "nazwa"


async def test_grade_that_does_not_exist(client, usos):
    usos.answer("services/grades/grade", None)

    assert await client.grade_service.get_grade("1", 1) is None


async def test_staff_page_by_page(client, usos):
    usos.answer("services/users/staff_index", {"users": [{"id": "1"}], "total": 9})

    page = await client.user_service.get_staff_index(["W4"], num=1)

    assert [user.id for user in page.items] == [1]
    assert page.total == 9


async def test_end_grades_with_weights(client, usos):
    usos.answer(
        "services/courses/user_ects_points",
        {TERM["id"]: {"MAT-1": "6.0", "WF-1": None}, "NOPE": {"OLD": "1"}},
    )
    usos.answer("services/terms/terms", {TERM["id"]: TERM, "NOPE": None})
    usos.answer(
        "services/grades/terms2",
        {
            TERM["id"]: {
                "MAT-1": {
                    "course_grades": [{"1": {"value_symbol": "5,0"}}],
                    "course_units_grades": {},
                }
            }
        },
    )
    [grade] = await client.helper.get_user_end_grades_with_weights()
    assert (grade.value, grade.weight) == (5.0, 6.0)
    assert grade.course_edition.course_id == "MAT-1"


async def test_end_grades_of_a_new_student(client, usos):
    usos.answer("services/courses/user_ects_points", {})
    assert await client.helper.get_user_end_grades_with_weights() == []


async def test_user_registrations(client, usos):
    usos.answer("services/registrations/user_registrations", [{"id": "R1"}])
    [registration] = await client.registration_service.get_user_registrations(
        active_only=False
    )
    assert registration.id == "R1"
    assert usos.last.params["active_only"] == "false"


async def test_method_info_with_fields(client, usos):
    usos.answer("services/apiref/method", {"name": "services/users/user"})
    await client.api_documentation_service.get_method_info(
        "users/user", fields=["name", "arguments"]
    )
    assert usos.last.params["fields"] == "name|arguments"


@pytest.mark.parametrize("who", ["participant", "user"])
async def test_groups_of_another_person(client, usos, who):
    """The API has no such parameter and would silently answer with one's own groups."""
    usos.answer(f"services/groups/{who}", {"groups": {}, "terms": []})
    with pytest.warns(UserWarning, match="user_id has no effect"):
        await getattr(client.group_service, f"get_groups_for_{who}")(user_id=1)
    assert "user_id" not in usos.last.params


async def test_timetable_of_several_groups(anonymous, usos):
    """The API wants the unit and the number of every group in one flat list."""
    usos.answer(
        "services/tt/classgroups",
        [
            {
                "type": "classgroup2",
                "start_time": "2026-10-01 08:15:00",
                "name": {"pl": "Wykład", "en": "Lecture"},
                "lecturer_ids": [123],
                "room_number": "203B",
            }
        ],
    )
    [activity] = await anonymous.timetable_service.get_groups_timetable(
        [("100", 1), ("200", 2)], start=date(2026, 10, 1)
    )
    assert usos.last.params == {"classgroup_ids": "100|1|200|2", "start": "2026-10-01"}
    assert activity.start_time == datetime(2026, 10, 1, 8, 15)
    assert activity.lecturer_ids == ["123"]


async def test_search_page_by_page(anonymous, usos):
    usos.answer(
        "services/fac/search",
        {"items": [{"id": "W04", "match": "<b>W</b>04"}], "next_page": True},
    )
    page = await anonymous.faculty_service.search_faculties("pl", "W", start=6)
    assert usos.last.params["start"] == "6"
    assert page.next_page is True
    assert page.items[0].match == "<b>W</b>04"


async def test_objects_that_do_not_exist_are_left_out(anonymous, usos):
    usos.answer("services/geo/buildings2", {"D-1": {"id": "D-1"}, "NOPE": None})
    buildings = await anonymous.building_service.get_buildings(["D-1", "NOPE"])
    assert list(buildings) == ["D-1"]


async def test_theses_of_a_user(client, usos):
    usos.answer("services/theses/user", {"authored_theses": [{"id": "1"}]})

    [thesis] = await client.thesis_service.get_user_theses(7, fields=["id", "titles"])

    assert thesis.id == "1"
    assert usos.last.params["fields"] == "authored_theses[id|titles]"


async def test_tree_of_a_course_test(client, usos):
    points = {"points": "4.5", "comment": None}
    task = {"id": 3, "type": "task", "students_points": points, "subnodes": None}
    folder = {"id": 2, "type": "folder", "subnodes": [task]}
    usos.answer("services/crstests/node2", {"id": 1, "subnodes": [folder]})

    root = await client.course_test_service.get_node("1")

    [folder] = root.subnodes
    [task] = folder.subnodes
    assert task.id == "3"
    assert task.students_points.points == 4.5


async def test_answers_to_a_survey(client, usos):
    answers = {"12": {"answers": ["34"], "comment": None}}
    usos.answer("services/surveys/fill_out2", {})

    assert await client.survey_service.fill_out_survey("5", answers) is None

    assert json.loads(usos.last.params["answers"]) == answers


async def test_points_with_the_time_of_the_last_change(client, usos):
    usos.answer("services/crstests/update_points", {"success": True})
    changed = datetime(2026, 12, 1, 10, 30)

    await client.course_test_service.update_points(
        node_id="3", new_points={"7": {"points": 5, "last_changed": changed}}
    )

    sent = json.loads(usos.last.params["new_points"])
    assert sent["7"]["last_changed"] == "2026-12-01 10:30:00"


async def test_article_without_an_event(client, usos):
    nothing = {"start_date": None, "end_date": None, "city": None, "geo_lat": None}
    pictures = {"original": None, "30x30": "https://usos.example/30.jpg"}
    article = {"id": "1", "event": nothing, "image_urls": pictures}
    usos.answer(
        "services/news/search", {"items": [{"article": article}], "next_page": False}
    )

    page = await client.news_service.search_articles(category_ids=["a", "b"])

    [match] = page.items
    assert match.article.event.start_date is None
    assert match.article.image_urls == pictures
    assert usos.last.params == {"category_ids": "a|b"}


async def test_photo(client, usos):
    usos.answer("services/photos/photo", "picture")

    assert await client.user_service.get_photo(7) == b"picture"


async def test_payment_with_amounts_as_text(client, usos):
    usos.answer(
        "services/payments/user_payments",
        [{"id": None, "saldo_amount": "-120.50", "currency": {"id": "PLN"}}],
    )

    [payment] = await client.payment_service.get_user_payments()

    assert payment.saldo_amount == -120.5
    assert payment.currency.id == "PLN"


async def test_custom_group_is_emptied_and_the_rest_stays(client, usos):
    usos.answer("services/csgroups/update", {})

    await client.user_group_service.update_custom_group("5", emails=[])

    assert usos.last.params == {"custom_group_id": "5", "emails": ""}


async def test_groups_in_groups(client, usos):
    inner = {"id": "2", "name": {"pl": "Rok 1", "en": "Year 1"}}
    usos.answer("services/prgroups/user", [{"id": "1", "subgroups": [inner]}])

    [group] = await client.user_group_service.get_primary_groups_of_user()

    assert group.subgroups[0].name.en == "Year 1"


async def test_preferences_in_groups(client, usos):
    checkbox = {"id": "news", "type": "checkbox", "value": True}
    usos.answer("services/uprefs/preference", {"type": "group", "entries": [checkbox]})

    group = await client.preference_service.get_preference("mails")

    assert group.entries[0].value is True


async def test_legacy_exam_reports_of_a_course_edition(client, usos):
    service = client.exam_report_service
    usos.answer(
        "services/examrep/course_edition",
        {"course_exam": None, "course_units_exams": {"123": {"id": "9"}, "124": None}},
    )
    reports = await service.get_course_edition_exam_report("C", "2026Z")
    assert reports["course_exam"] is None
    assert reports["course_units_exams"]["123"].id == "9"
    assert reports["course_units_exams"]["124"] is None

    usos.answer(
        "services/examrep/course_edition2",
        {"course_exams": [{"id": "8"}], "course_units_exams": {"123": [{"id": "9"}]}},
    )
    reports = await service.get_course_edition_exam_reports("C", "2026Z")
    assert reports["course_exams"][0].id == "8"
    assert reports["course_units_exams"]["123"][0].id == "9"


async def test_legacy_exam_reports_of_a_user(client, usos):
    answer = {
        "course_grades": [{"id": "8"}],
        "course_units_grades": {"123": {"id": "10"}},
    }
    usos.answer("services/examrep/user", {"2026Z": {"C": answer}})
    reports = await client.exam_report_service.get_legacy_user_exam_reports("2026Z")
    assert reports["2026Z"]["C"]["course_grades"][0].id == "8"
    assert reports["2026Z"]["C"]["course_units_grades"]["123"].id == "10"


async def test_class_group_keeps_the_grades_of_all_sessions(client, usos):
    def grade(symbol, session):
        return {
            "user": {"id": "7"},
            "grade_value": {"symbol": symbol},
            "examrep_session": {"id": "1", "number": session},
        }

    usos.answer(
        "services/examrep2/class_group",
        {"grades": [grade("2", 1), grade("4", 2)]},
    )
    group = await client.exam_report_service.get_class_group(1, "U", 1, ["grades"])
    assert [g.grade_value.symbol for g in group.student_grades] == ["2", "4"]
    assert group.grades["7"].grade_value.symbol == "4"  # as in 0.5.0


async def test_what_the_user_is_in_a_group(client, usos):
    group = {"course_unit_id": "1", "group_number": 2, "relationship_type": "lecturer"}
    usos.answer(
        "services/groups/user", {"terms": [{"id": "T"}], "groups": {"T": [group]}}
    )
    [found] = await client.group_service.get_groups_for_user()
    assert found.relationship_type == "lecturer"


async def test_several_programmes(anonymous, usos):
    usos.answer("services/progs/programmes", {"A": {"id": "A"}, "B": {"id": "B"}})
    for ids in (["A", "B"], "A|B"):
        found = await anonymous.programme_service.get_programmes(ids)
        assert list(found) == ["A", "B"]
        assert usos.last.params["programme_ids"] == "A|B"


async def test_theses_of_users(client, usos):
    usos.answer(
        "services/theses/users",
        {"1": {"authored_theses": [{"id": "7"}]}, "2": None},
    )
    theses = await client.thesis_service.get_theses_of_users(["1", "2"], fields=["id"])
    assert [thesis.id for thesis in theses["1"]] == ["7"]
    assert "2" not in theses
    assert usos.last.params == {"user_ids": "1|2", "fields": "authored_theses[id]"}


async def test_attachment(client, usos):
    usos.answer("services/mailclient/put_attachment", {"attachment_id": 5})
    content = bytes(range(256))
    attachment_id = await client.mail_service.add_attachment(
        "3", content, "zażółć & 1.pdf", description="a|b = c"
    )
    assert attachment_id == "5"
    assert usos.last.params == {
        "message_id": "3",
        "filename": "zażółć & 1.pdf",
        "description": "a|b = c",
    }
    assert usos.last.files == {"data": ("zażółć & 1.pdf", content)}


async def test_failed_upload(client, usos):
    usos.answer("services/mailclient/put_attachment", {"message": "No."}, status=400)
    with pytest.raises(USOSAPIException, match="No."):
        await client.mail_service.add_attachment("3", b"file", "file.txt")


async def test_questions_of_a_slip(client, usos):
    usos.answer(
        "services/slips/slip",
        {
            "id": "1",
            "user_roles": ["client"],
            "questions": {
                "4": [{"id": "9", "answer": "Tak", "answer_status": "cleared"}]
            },
        },
    )
    slip = await client.slip_service.get_slip("1", fields="id|user_roles|questions")
    assert slip.questions["4"][0].answer == "Tak"


async def test_answers_without_an_id(client, usos):
    usos.answer("services/attendance/create_from_tt2", {})
    create = client.attendance_service.create_lists_from_timetable
    assert await create("5", [1, 2], "intramural") is None
    assert usos.last.params["group_numbers"] == "1|2"
    usos.answer("services/slips/update_question", {"success": True})
    assert await client.slip_service.update_question("5", question="Czy?") is None
