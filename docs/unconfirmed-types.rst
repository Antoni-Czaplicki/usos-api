.. Written by scripts/reference.py docs, do not edit.

Types that are not confirmed
============================

The reference gives no exact type for these 168 fields and they are not in the public answers we have looked at.
The type in the code is the most likely one. A value that does not fit is kept as it came and raises no error.

- ``Activity``: group_number, slot_number
- ``BankAccount``: account_number, account_owner, name, title_prefix, faculty, currency, swift
- ``CalendarEvent``: id
- ``Card``: barcode_number, expiration_date, date_of_issue, student_number
- ``CommitteeFunction``: name
- ``CommitteeMember``: start_date, end_date, comment
- ``Consumer``: name, email, is_verified
- ``CourseEditionConducted``: id
- ``CourseTestNode``: stats
- ``CoursesCart``: choice_number, registrations_count
- ``CustomGroup``: name
- ``DeprecatedInfo``: present_until
- ``Document``: published_date, delivered_date
- ``EventSubscription``: event_type
- ``Exam``: code, preferences_limit, micro_round_length, micro_break_length, students_count
- ``ExamGroup``: number
- ``ExamReport``: type_id
- ``ExamReport2``: edit_access
- ``ExamReport2Session``: number, status
- ``ExamReport2StudentGrade``: comment, private_comment
- ``ExamReport2UserGrade``: comment
- ``ExamReportGradeDistributionItem``: grade_symbol, percentage
- ``ExamReportIssuerGrade``: value_symbol, exam_session_number, comment, private_comment
- ``ExamReportSession``: number, status
- ``ExamSlot``: number, capacity, attendees_count, start, end
- ``ExternalIds``: orcid
- ``FolderNodeDetails``: points_min, points_max
- ``Grade``: value_symbol, exam_session_number, comment, private_comment
- ``GradeNodeDetails``: grade_type
- ``GuideEntry``: title
- ``GuidePage``: title
- ``Installment``: amount, payment_date, number
- ``InstallmentPlan``: currency
- ``InstitutionalAddress``: email
- ``MeetingDate``: seats_limit, reserve_seats_limit, registered_participants_count, accepted_participants_count, waiting_participants_count
- ``MeetingParticipant``: external_first_name, external_last_name, external_email, external_contact, lecturer_actions, user_actions, substantiation_message, rejection_substantiation_message
- ``Message``: subject, date, content, attachments_lifetime, recipients_valid, recipients_count, emails_count
- ``MessageAttachment``: filename, size, description
- ``MessageRecipient``: email
- ``MobileCard``: expected_expiration_date
- ``MobileCardOrder``: token, distribution_pass, student_number, expiration_date
- ``Payment``: id, saldo_amount, date_of_plan_choice, account_number, payment_deadline, bonus_deadline, bonus_amount, has_bonus, interest, total_amount, currency, faculty, default_choice_date
- ``PhoneType``: id, description
- ``PlacementTestResult``: value
- ``Position``: name
- ``Preference``: value
- ``PreferenceItem``: value
- ``PrimaryGroup``: auto_assigned
- ``Ranking``: code, is_summary, course_group_flag, ranking_code, precision
- ``Registration``: www_instance
- ``RegistrationCourse``: limits, www_instance
- ``RegistrationRound``: rank_code
- ``RegistrationRoundCourse``: registrations_count, user_choice_number
- ``Remittance``: remaining, description, amount, status, is_settled, date, currency, faculty
- ``RoomAttribute``: count
- ``Statement``: send_after, sent_at
- ``StudentPoints``: points, automatic_points, automatic_error, comment, last_changed
- ``StudentProgramme``: admission_date
- ``StudentTestGrade``: automatic_error, private_comment, comment
- ``Survey``: can_i_fill_out, did_i_fill_out
- ``TaskNodeDetails``: points_precision
- ``TokenRegistrationCourse``: limits
- ``TokenRegistrationRound``: selection_limit, is_dedicated, is_exchange, is_only_entitled, micro_round_length, micro_break_length, is_prioritized, first_round_scale
- ``User``: first_name, middle_names, last_name, email, alt_email

Other types than in the reference
---------------------------------

- ``Group.relationship_type``: in the text about the answer of groups/user
- ``CourseAttribute2.value_type``: in the public answers, see scripts/observe_types.py
- ``CourseAttributeValue.label``: in the public answers, see scripts/observe_types.py
- ``FacultyMatch.match``: in the default value of the argument fields
- ``ProgrammeStage.code``: was in 0.5.0
- ``ProgrammeStage.description``: was in 0.5.0
- ``GradeValue.decimal_value``: a text in grades/grade_type, with the word None for no number; read as a number
- ``User.id``: text according to the reference, but it was a number in 0.5.0
- ``Grade.exam_id``: text according to the reference, but it was a number in 0.5.0
- ``Grade.modification_author``: an ID according to the reference, read as a user with this ID
- ``ExamReportIssuerGrade.modification_author``: an ID according to the reference, read as a user with this ID
- ``ExamReport2ClassGroup.grades``: a dictionary with the grades by user, as in 0.5.0
- ``ExamReport2Session.all_grades``: a dictionary with the grades by user, as in 0.5.0
- ``EmploymentPosition.faculty``: a faculty; the word LangDict is about its name
- ``CourseUnit.profile_url``: courses/unit sends a list with one address, the address is used
- ``ExamReportCourseUnit.profile_url``: as in CourseUnit
- ``course_service.get_course.course_id``: one course; the reference repeats the text of courses/courses
- ``group_service.get_group_by_id.group_id``: an ID is text everywhere else, and it is sent as text anyway
- ``group_service.get_group_by_id.course_unit_id``: an ID is text everywhere else, and it is sent as text anyway
