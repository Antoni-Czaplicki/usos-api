# Changelog

The versions follow [SemVer](https://semver.org). Before 1.0 a change that can break an application raises the second
number (0.5 → 0.6), and everything else raises the third (0.6.0 → 0.6.1).

## 0.6.0 - not released

The library now knows the whole USOS API. Everything that worked in 0.5.0 keeps its name and its parameters, but a few
answers have changed, see "Changes that can break an application".

### New

- `client.call("module/method", …)` and `client.download(…)` reach every method of the API, also those without a
  function of their own.
- Functions and models for 450 methods, before that for 42. These are all methods that an ordinary application can use,
  except for 20 that [the documentation](https://usos-api.readthedocs.io/en/latest/design.html) names. New services:
  `attendance_service`, `building_service`, `calendar_service`, `card_service`, `committee_service`,
  `course_test_service`, `document_service`, `exam_service`, `faculty_service`, `file_service`, `guide_service`,
  `housing_service`, `mail_service`, `meeting_service`, `mobility_service`, `news_service`, `notification_service`,
  `payment_service`, `placement_test_service`, `preference_service`, `slip_service`, `survey_service`,
  `thesis_service`, `timetable_service` and `user_group_service`. The services from 0.5.0 have many new functions.
- `mail_service.add_attachment()` and `connection.upload()` send files.
- `Installation` and `client.detect_installation()` for servers with different versions of USOS API. A client is made
  with an address, as before, or with an `Installation`: `USOSClient(installation, key, secret)`.
- `api_server_service.get_installations()` lists the servers of all universities.
- `USOSClient(…, timeout=30)` limits the time of a request, in seconds. Without it the limit is 5 minutes, as before.
- `MethodNotAvailableException` and `FieldNotAvailableException`, both kinds of `USOSAPIException`, name the method or
  the field that a server does not have. All errors of the API contain its message.
- `ConnectionFailedException`, also a `USOSAPIException`, when there is no answer: the server cannot be reached, the
  time is over, or the certificate is not accepted.
- `USOSClient(…, ssl_context=context)` takes your own settings for checking certificates.
- The types of the fields are checked against the reference of the API. The package has type hints for mypy and other
  type checkers (`py.typed`).
- `usos_api.__version__`.
- The library has a license: MIT.
- New documentation, with guides, examples, and a table of fields for every model.

### Fixed

- Booleans, lists, dates and dictionaries in parameters are written the way the API expects them.
- Empty answers and fields that are `null` no longer cause errors, for example a faculty without a cover picture.
- `GradeValue.decimal_value` can be read when the server sends the word `None` for grades like NK or zal.
- `exam_report_service.get_course_edition_exam_report()` lost the reports of course units, and
  `get_legacy_user_exam_reports()` failed on them.
- `exam_report_service.get_class_group()` kept one grade of a user who has grades in two sessions. All grades are in
  the new field `student_grades`; `grades` stays as it was.
- `course_service.get_course_edition()` failed when asked for the field `grades`. It is now a `CourseEditionGrades`, as in
  `grade_service.get_course_edition_grades()`.
- `Group.relationship_type` tells if the current user is a participant or a lecturer.
- `connection.test_connection()` returns `False` when the server cannot be reached, and logs the reason as a warning.
- `CERTIFICATE_VERIFY_FAILED` on macOS for 13 of 45 servers, among them Wrocław Tech. The certificate authorities of
  [certifi](https://pypi.org/project/certifi/), a new dependency, are accepted in addition to those of the computer.
- Signing in at an address that is not a USOS API server raises a `USOSAPIException` that says so.
- Files with saved tokens can be read only by their owner.
- Updated dependencies with known security problems.

### Changes that can break an application

- `group_service.get_group_by_id()` returns a `Group`. In 0.5.0 it promised a list, but every real answer caused an
  error.
- `user_service.get_user()` raises a `USOSAPIException` for a user that does not exist.
- `group_service.get_groups_for_participant()` and `get_groups_for_user()` warn when they get `user_id`: the API
  ignores it and answers for the current user.
- The address has to start with `https://`, because every request carries the access token. `http://` raises a
  `ValueError`, except for `localhost`.
- Problems with the connection raise a `ConnectionFailedException` in place of the errors of aiohttp, and an answer that
  is not JSON raises a `USOSAPIException`. The original error is in `__cause__`.
- `connection.base_address` cannot be assigned any more. Make a new client for another server.
- Values in `photo_urls`, `static_map_urls`, `logo_urls` and `cover_urls` can be `None`.
- In the answers of `get_course_edition_exam_report()` and `get_legacy_user_exam_reports()`, `course_units_exams` and
  `course_units_grades` are dictionaries by the ID of the course unit.
- Some fields had a type that the API never sends. They have the right one now:

  | Field | 0.5.0 | 0.6.0 |
  | --- | --- | --- |
  | `Course.attributes2` | list of `CourseAttribute` | list of `CourseAttribute2` |
  | `CourseEdition.attributes` | list of dictionaries | list of `CourseAttribute` |
  | `CourseUnit.class_groups` | list of `Group` | list of `ClassGroup` |
  | `EmploymentPosition.faculty` | `LangDict` | `Faculty` |
  | `ExamReport2.edit_access` | list of `ExternalObject` | the flag as it comes |
  | `GradeValue.order_key` | whole number or text | number with a fraction or text |
  | `PostalAddress.type_name` | text | `LangDict` |
  | `Registration.faculty` | text | `Faculty` |
  | `RegistrationCourse.limits` | dictionary | whole number |
  | `User.citizenship` | text | `Country` |
  | `User.room` | text | `Room` |

- `CourseUnit.id` can be `None`, like every other field.
- A new value of `User.sex` or `User.email_access` that the library does not know is kept as text.
- `group_service.get_groups_by_ids()` leaves out groups that do not exist.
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
