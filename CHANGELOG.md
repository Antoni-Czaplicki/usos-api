# Changelog

The versions follow [SemVer](https://semver.org). Before 1.0 a change that can break an application raises the second
number (0.5 → 0.6), and everything else raises the third (0.6.0 → 0.6.1).

## 0.6.0 - not released

The library now knows the whole USOS API. Everything that worked in 0.5.0 keeps its name and its parameters, but a few
answers have changed, see "Changes that can break an application".

### New

- `client.call("module/method", …)` and `client.download(…)` reach every method of the API, also those without a
  function of their own.
- Functions and models for 260 methods, before that for 42. New services: `building_service`, `calendar_service`,
  `card_service`, `committee_service`, `course_test_service`, `document_service`, `exam_service`, `faculty_service`,
  `guide_service`, `mail_service`, `meeting_service`, `news_service`, `notification_service`, `payment_service`,
  `placement_test_service`, `preference_service`, `survey_service`, `thesis_service`, `timetable_service` and
  `user_group_service`. The services from 0.5.0 have many new functions.
- `Installation` and `client.detect_installation()` for servers with different versions of USOS API.
- `MethodNotAvailableException` and `FieldNotAvailableException`, both kinds of `USOSAPIException`, name the method or
  the field that a server does not have. All errors of the API contain its message.
- The types of the fields are checked against the reference of the API. The package has type hints for mypy and other
  type checkers (`py.typed`).
- `usos_api.__version__`.

### Fixed

- Booleans, lists, dates and dictionaries in parameters are written the way the API expects them.
- Empty answers and fields that are `null` no longer cause errors.
- Files with saved tokens can be read only by their owner.
- Updated dependencies with known security problems.

### Changes that can break an application

- `group_service.get_group_by_id()` returns a `Group`. In 0.5.0 it promised a list, but every real answer caused an
  error.
- `user_service.get_user()` raises a `USOSAPIException` for a user that does not exist.
- `group_service.get_groups_for_participant()` and `get_groups_for_user()` warn when they get `user_id`: the API
  ignores it and answers for the current user.
- Some fields had a type that the API never sends. They have the right one now:

  | Field | 0.5.0 | 0.6.0 |
  | --- | --- | --- |
  | `Course.attributes2` | list of `CourseAttribute` | list of `CourseAttribute2` |
  | `CourseEdition.attributes` | list of dictionaries | list of `CourseAttribute` |
  | `CourseUnit.class_groups` | list of `Group` | list of `ClassGroup` |
  | `EmploymentPosition.faculty` | `LangDict` | `Faculty` |
  | `PostalAddress.type_name` | text | `LangDict` |
  | `Registration.faculty` | text | `Faculty` |
  | `User.citizenship` | text | `Country` |
  | `User.room` | text | `Room` |

- `CourseUnit.id` can be `None`, like every other field.
- The methods `get()` and `post()` of the connection return `Any`, because the API also answers with lists and text.

### Planned for 1.0

These stay as they are in 0.6, because changing them would break applications:

- `User.id` and `Grade.exam_id` are numbers, although the API calls them text.
- `coordinators`, `lecturers` and `participants` of a `CourseEdition` are dictionaries and not `User` objects.
- `ExternalObject` in the models of exam reports in place of the models that exist now.
- `grade_service.get_grades_by_terms()` keeps one grade when two exam reports of a course unit have the same session
  number. `get_course_edition_grades()` keeps all.
- The parameter `user_id` without effect in two functions of `group_service`.
- `python-dotenv` is installed with the package, but only the example `run.py` needs it.

## 0.5.0 - 2026-11-19

- `programme_service.get_student_programmes()`

## Older versions

See the [releases](https://github.com/Antoni-Czaplicki/usos-api/releases) and the
[tags](https://github.com/Antoni-Czaplicki/usos-api/tags).
