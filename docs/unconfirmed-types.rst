.. Written by scripts/reference.py docs, do not edit.

Types that are not confirmed
============================

The reference gives no exact type for these 82 fields and they are not in the public answers we have looked at.
The type in the code is the most likely one. A value that does not fit is kept as it came and raises no error.

- ``Activity``: type, group_number, room_number, slot_number
- ``ClassGroup``: number
- ``CommonGroup``: my_role, his_role
- ``Consumer``: name, email, is_verified
- ``Country``: id
- ``CourseEdition``: passing_status
- ``CourseEditionConducted``: id, course, term
- ``CourseMatch``: course_id
- ``CoursesCart``: user_registration_status, choice_number, registrations_count, registration_status
- ``DeprecatedInfo``: present_until
- ``EmploymentFunction``: faculty
- ``ExamReport``: type_id
- ``ExamReport2``: edit_access
- ``ExamReport2Session``: number, status
- ``ExamReport2StudentGrade``: comment, private_comment, why_cannot_edit
- ``ExamReport2UserGrade``: comment
- ``ExamReportGradeDistributionItem``: grade_symbol, percentage
- ``ExamReportIssuerGrade``: value_symbol, exam_session_number, comment, private_comment
- ``ExamReportSession``: number, status
- ``ExamReportSessionAccess``: cause
- ``ExternalIds``: orcid
- ``FacultyPhoneNumber``: comment, type
- ``Grade``: value_symbol, exam_session_number, comment, private_comment
- ``GradeValue``: decimal_value
- ``Group``: group_number
- ``Link``: programme, stage
- ``PhoneType``: id, description
- ``Position``: name
- ``PostalAddress``: type
- ``PreviousName``: first_name, last_name, until
- ``ProgrammeMatch``: match
- ``Ranking``: code, is_summary, course_group_flag, ranking_code, precision
- ``Registration``: www_instance
- ``RegistrationCourse``: limits, www_instance
- ``RegistrationRound``: status, registration_mode, rank_code
- ``RoomAttribute``: count
- ``StudentProgramme``: status, admission_date
- ``Title``: before, after
- ``User``: first_name, middle_names, last_name, sex, email_access, email, alt_email
- ``UserMatch``: match

Other types than in the reference
---------------------------------

- ``CourseAttribute2.value_type``: in the public answers, see scripts/observe_types.py
- ``CourseAttributeValue.label``: in the public answers, see scripts/observe_types.py
- ``FacultyMatch.match``: in the default value of the argument fields
- ``ProgrammeStage.code``: was in 0.5.0
- ``ProgrammeStage.description``: was in 0.5.0
- ``User.id``: text according to the reference, but it was a number in 0.5.0
- ``Grade.exam_id``: text according to the reference, but it was a number in 0.5.0
- ``Grade.modification_author``: an ID according to the reference, read as a user with this ID
- ``ExamReportIssuerGrade.modification_author``: an ID according to the reference, read as a user with this ID
- ``ExamReport2ClassGroup.grades``: a dictionary with the grades by user, as in 0.5.0
- ``ExamReport2Session.all_grades``: a dictionary with the grades by user, as in 0.5.0
- ``EmploymentPosition.faculty``: a faculty; the word LangDict is about its name
- ``CourseUnit.profile_url``: courses/unit sends a list with one address, the address is used
- ``ExamReportCourseUnit.profile_url``: as in CourseUnit
- ``group_service.get_group_by_id.group_id``: an ID is text everywhere else, and it is sent as text anyway
- ``group_service.get_group_by_id.course_unit_id``: an ID is text everywhere else, and it is sent as text anyway
