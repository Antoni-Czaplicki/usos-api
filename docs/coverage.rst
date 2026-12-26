.. Written by scripts/reference.py docs, do not edit.

Coverage
========

Which function calls which method of the USOS API. A method without a function can be called with
:py:meth:`client.call() <usos_api.client.USOSClient.call>`.

The USOS API has 598 methods (version 7.3.1.1-2, https://apps.usos.pwr.edu.pl/, 2026-12-25).
470 of them are open to ordinary applications and not deprecated, and 450 of those have a function.

Notes in the tables:

- *beta*: may change without notice
- *administrator*: needs a consumer key with administrative rights
- *38 / 45*: only 38 of the 45 servers we asked have the method

adm_documents
-------------

.. csv-table::
   :header: Method, Function, Notes
   :widths: 28 54 18

   "`document <https://apps.usos.pwr.edu.pl/developers/api/services/adm_documents/#document>`__",":py:meth:`document_service.get_document <usos_api.services.DocumentService.get_document>`",""
   "`generate_code <https://apps.usos.pwr.edu.pl/developers/api/services/adm_documents/#generate_code>`__",":py:meth:`document_service.send_code <usos_api.services.DocumentService.send_code>`",""
   "`get_upd <https://apps.usos.pwr.edu.pl/developers/api/services/adm_documents/#get_upd>`__",":py:meth:`document_service.get_delivery_confirmation <usos_api.services.DocumentService.get_delivery_confirmation>`",""
   "`get_upo <https://apps.usos.pwr.edu.pl/developers/api/services/adm_documents/#get_upo>`__",":py:meth:`document_service.get_receipt <usos_api.services.DocumentService.get_receipt>`",""
   "`receive <https://apps.usos.pwr.edu.pl/developers/api/services/adm_documents/#receive>`__",":py:meth:`document_service.receive_document <usos_api.services.DocumentService.receive_document>`",""
   "`user_documents <https://apps.usos.pwr.edu.pl/developers/api/services/adm_documents/#user_documents>`__",":py:meth:`document_service.get_documents <usos_api.services.DocumentService.get_documents>`",""

apiref
------

.. csv-table::
   :header: Method, Function, Notes
   :widths: 28 54 18

   "`method <https://apps.usos.pwr.edu.pl/developers/api/services/apiref/#method>`__",":py:meth:`api_documentation_service.get_method_info <usos_api.services.APIDocumentationService.get_method_info>`",""
   "`method_index <https://apps.usos.pwr.edu.pl/developers/api/services/apiref/#method_index>`__",":py:meth:`api_documentation_service.get_method_index <usos_api.services.APIDocumentationService.get_method_index>`",""
   "`module <https://apps.usos.pwr.edu.pl/developers/api/services/apiref/#module>`__",":py:meth:`api_documentation_service.get_module_info <usos_api.services.APIDocumentationService.get_module_info>`",""
   "`scopes <https://apps.usos.pwr.edu.pl/developers/api/services/apiref/#scopes>`__",":py:meth:`api_documentation_service.get_scopes <usos_api.services.APIDocumentationService.get_scopes>`",""

apisrv
------

.. csv-table::
   :header: Method, Function, Notes
   :widths: 28 54 18

   "`consumer <https://apps.usos.pwr.edu.pl/developers/api/services/apisrv/#consumer>`__",":py:meth:`api_server_service.get_consumer_info <usos_api.services.APIServerService.get_consumer_info>`",""
   "`installation <https://apps.usos.pwr.edu.pl/developers/api/services/apisrv/#installation>`__","``detect_installation``",""
   "`installations <https://apps.usos.pwr.edu.pl/developers/api/services/apisrv/#installations>`__",":py:meth:`api_server_service.get_installations <usos_api.services.APIServerService.get_installations>`",""
   "`mobile_usos_config <https://apps.usos.pwr.edu.pl/developers/api/services/apisrv/#mobile_usos_config>`__",":py:meth:`api_server_service.get_mobile_usos_config <usos_api.services.APIServerService.get_mobile_usos_config>`","38 / 45"
   "`now <https://apps.usos.pwr.edu.pl/developers/api/services/apisrv/#now>`__",":py:meth:`api_server_service.get_server_time <usos_api.services.APIServerService.get_server_time>`, ``test_connection``",""

apistlog
--------

.. csv-table::
   :header: Method, Function, Notes
   :widths: 28 54 18

   "`formatted <https://apps.usos.pwr.edu.pl/developers/api/services/apistlog/#formatted>`__","","administrator, beta"
   "`raw <https://apps.usos.pwr.edu.pl/developers/api/services/apistlog/#raw>`__","","administrator, beta"

attendance
----------

.. csv-table::
   :header: Method, Function, Notes
   :widths: 28 54 18

   "`attendance <https://apps.usos.pwr.edu.pl/developers/api/services/attendance/#attendance>`__",":py:meth:`attendance_service.get_attendances <usos_api.services.AttendanceService.get_attendances>`","beta"
   "`attendance_list <https://apps.usos.pwr.edu.pl/developers/api/services/attendance/#attendance_list>`__","","deprecated"
   "`attendance_list2 <https://apps.usos.pwr.edu.pl/developers/api/services/attendance/#attendance_list2>`__",":py:meth:`attendance_service.get_attendance_list <usos_api.services.AttendanceService.get_attendance_list>`","beta, 41 / 45"
   "`attendance_lists <https://apps.usos.pwr.edu.pl/developers/api/services/attendance/#attendance_lists>`__","","deprecated"
   "`attendance_lists2 <https://apps.usos.pwr.edu.pl/developers/api/services/attendance/#attendance_lists2>`__",":py:meth:`attendance_service.get_attendance_lists <usos_api.services.AttendanceService.get_attendance_lists>`","beta, 41 / 45"
   "`attendance_registration_config <https://apps.usos.pwr.edu.pl/developers/api/services/attendance/#attendance_registration_config>`__",":py:meth:`attendance_service.get_registration_config <usos_api.services.AttendanceService.get_registration_config>`","beta, 17 / 45"
   "`attendance_summaries <https://apps.usos.pwr.edu.pl/developers/api/services/attendance/#attendance_summaries>`__",":py:meth:`attendance_service.get_summaries <usos_api.services.AttendanceService.get_summaries>`","beta, 41 / 45"
   "`change_list_mode <https://apps.usos.pwr.edu.pl/developers/api/services/attendance/#change_list_mode>`__",":py:meth:`attendance_service.change_list_mode <usos_api.services.AttendanceService.change_list_mode>`","beta"
   "`course_unit <https://apps.usos.pwr.edu.pl/developers/api/services/attendance/#course_unit>`__",":py:meth:`attendance_service.get_lists_of_course_unit <usos_api.services.AttendanceService.get_lists_of_course_unit>`","beta, 41 / 45"
   "`create_attendance_list <https://apps.usos.pwr.edu.pl/developers/api/services/attendance/#create_attendance_list>`__",":py:meth:`attendance_service.create_attendance_list <usos_api.services.AttendanceService.create_attendance_list>`","beta"
   "`create_from_tt <https://apps.usos.pwr.edu.pl/developers/api/services/attendance/#create_from_tt>`__","","deprecated"
   "`create_from_tt2 <https://apps.usos.pwr.edu.pl/developers/api/services/attendance/#create_from_tt2>`__",":py:meth:`attendance_service.create_lists_from_timetable <usos_api.services.AttendanceService.create_lists_from_timetable>`","beta, 41 / 45"
   "`delete_attendance <https://apps.usos.pwr.edu.pl/developers/api/services/attendance/#delete_attendance>`__",":py:meth:`attendance_service.delete_attendance <usos_api.services.AttendanceService.delete_attendance>`","beta, 41 / 45"
   "`delete_list <https://apps.usos.pwr.edu.pl/developers/api/services/attendance/#delete_list>`__",":py:meth:`attendance_service.delete_attendance_list <usos_api.services.AttendanceService.delete_attendance_list>`","beta"
   "`get_qr_code <https://apps.usos.pwr.edu.pl/developers/api/services/attendance/#get_qr_code>`__",":py:meth:`attendance_service.get_qr_code <usos_api.services.AttendanceService.get_qr_code>`","beta, 17 / 45"
   "`group <https://apps.usos.pwr.edu.pl/developers/api/services/attendance/#group>`__","","deprecated"
   "`group2 <https://apps.usos.pwr.edu.pl/developers/api/services/attendance/#group2>`__",":py:meth:`attendance_service.get_lists_of_group <usos_api.services.AttendanceService.get_lists_of_group>`","beta, 41 / 45"
   "`register_attendance <https://apps.usos.pwr.edu.pl/developers/api/services/attendance/#register_attendance>`__",":py:meth:`attendance_service.register_attendance <usos_api.services.AttendanceService.register_attendance>`","beta, 17 / 45"
   "`student_attendances <https://apps.usos.pwr.edu.pl/developers/api/services/attendance/#student_attendances>`__",":py:meth:`attendance_service.get_student_attendances <usos_api.services.AttendanceService.get_student_attendances>`","beta, 41 / 45"
   "`update_attendance <https://apps.usos.pwr.edu.pl/developers/api/services/attendance/#update_attendance>`__",":py:meth:`attendance_service.update_attendance <usos_api.services.AttendanceService.update_attendance>`","beta"
   "`update_attendance_registration_config <https://apps.usos.pwr.edu.pl/developers/api/services/attendance/#update_attendance_registration_config>`__",":py:meth:`attendance_service.update_registration_config <usos_api.services.AttendanceService.update_registration_config>`","beta, 17 / 45"
   "`update_attendances <https://apps.usos.pwr.edu.pl/developers/api/services/attendance/#update_attendances>`__",":py:meth:`attendance_service.update_attendances <usos_api.services.AttendanceService.update_attendances>`","beta, 41 / 45"
   "`update_student_attendances <https://apps.usos.pwr.edu.pl/developers/api/services/attendance/#update_student_attendances>`__",":py:meth:`attendance_service.update_student_attendances <usos_api.services.AttendanceService.update_student_attendances>`","beta, 41 / 45"
   "`user <https://apps.usos.pwr.edu.pl/developers/api/services/attendance/#user>`__","","deprecated"
   "`user2 <https://apps.usos.pwr.edu.pl/developers/api/services/attendance/#user2>`__",":py:meth:`attendance_service.get_lists_of_lecturer <usos_api.services.AttendanceService.get_lists_of_lecturer>`","beta, 41 / 45"

blobbox
-------

.. csv-table::
   :header: Method, Function, Notes
   :widths: 28 54 18

   "`blob <https://apps.usos.pwr.edu.pl/developers/api/services/blobbox/#blob>`__","","administrator"
   "`blobs <https://apps.usos.pwr.edu.pl/developers/api/services/blobbox/#blobs>`__","","administrator"
   "`chmod <https://apps.usos.pwr.edu.pl/developers/api/services/blobbox/#chmod>`__","","administrator"
   "`consumer <https://apps.usos.pwr.edu.pl/developers/api/services/blobbox/#consumer>`__","","administrator"
   "`delete <https://apps.usos.pwr.edu.pl/developers/api/services/blobbox/#delete>`__","","administrator"
   "`get <https://apps.usos.pwr.edu.pl/developers/api/services/blobbox/#get>`__",":py:meth:`file_service.get_file <usos_api.services.FileService.get_file>`",""
   "`inspect_blob <https://apps.usos.pwr.edu.pl/developers/api/services/blobbox/#inspect_blob>`__",":py:meth:`file_service.get_content_type <usos_api.services.FileService.get_content_type>`","beta"
   "`put <https://apps.usos.pwr.edu.pl/developers/api/services/blobbox/#put>`__","","administrator"
   "`put_base64 <https://apps.usos.pwr.edu.pl/developers/api/services/blobbox/#put_base64>`__","","administrator"
   "`put_sha1 <https://apps.usos.pwr.edu.pl/developers/api/services/blobbox/#put_sha1>`__","","administrator"
   "`put_text <https://apps.usos.pwr.edu.pl/developers/api/services/blobbox/#put_text>`__","","administrator"
   "`put_unsigned <https://apps.usos.pwr.edu.pl/developers/api/services/blobbox/#put_unsigned>`__","",""
   "`user <https://apps.usos.pwr.edu.pl/developers/api/services/blobbox/#user>`__","","administrator"
   "`users <https://apps.usos.pwr.edu.pl/developers/api/services/blobbox/#users>`__","","administrator"
   "`users_all <https://apps.usos.pwr.edu.pl/developers/api/services/blobbox/#users_all>`__","","administrator"

calendar
--------

.. csv-table::
   :header: Method, Function, Notes
   :widths: 28 54 18

   "`calendar_event <https://apps.usos.pwr.edu.pl/developers/api/services/calendar/#calendar_event>`__",":py:meth:`calendar_service.get_event <usos_api.services.CalendarService.get_event>`","beta"
   "`search <https://apps.usos.pwr.edu.pl/developers/api/services/calendar/#search>`__",":py:meth:`calendar_service.search_events <usos_api.services.CalendarService.search_events>`","beta"

cards
-----

.. csv-table::
   :header: Method, Function, Notes
   :widths: 28 54 18

   "`card <https://apps.usos.pwr.edu.pl/developers/api/services/cards/#card>`__","","administrator"
   "`check_orders_status <https://apps.usos.pwr.edu.pl/developers/api/services/cards/#check_orders_status>`__","","administrator"
   "`make_mcard_order <https://apps.usos.pwr.edu.pl/developers/api/services/cards/#make_mcard_order>`__",":py:meth:`card_service.order_mobile_card <usos_api.services.CardService.order_mobile_card>`",""
   "`mark_student_card_prolonged <https://apps.usos.pwr.edu.pl/developers/api/services/cards/#mark_student_card_prolonged>`__","","administrator"
   "`mcard <https://apps.usos.pwr.edu.pl/developers/api/services/cards/#mcard>`__","","deprecated"
   "`mcard2 <https://apps.usos.pwr.edu.pl/developers/api/services/cards/#mcard2>`__",":py:meth:`card_service.get_mobile_card <usos_api.services.CardService.get_mobile_card>`",""
   "`mcard_order <https://apps.usos.pwr.edu.pl/developers/api/services/cards/#mcard_order>`__","","deprecated"
   "`mcard_order2 <https://apps.usos.pwr.edu.pl/developers/api/services/cards/#mcard_order2>`__",":py:meth:`card_service.get_mobile_card_order <usos_api.services.CardService.get_mobile_card_order>`",""
   "`revoke_mcard <https://apps.usos.pwr.edu.pl/developers/api/services/cards/#revoke_mcard>`__",":py:meth:`card_service.revoke_mobile_card <usos_api.services.CardService.revoke_mobile_card>`",""
   "`student_card_data <https://apps.usos.pwr.edu.pl/developers/api/services/cards/#student_card_data>`__","","administrator"
   "`user <https://apps.usos.pwr.edu.pl/developers/api/services/cards/#user>`__",":py:meth:`card_service.get_cards <usos_api.services.CardService.get_cards>`",""
   "`user_cards <https://apps.usos.pwr.edu.pl/developers/api/services/cards/#user_cards>`__",":py:meth:`card_service.get_cards_data <usos_api.services.CardService.get_cards_data>`",""

committees
----------

.. csv-table::
   :header: Method, Function, Notes
   :widths: 28 54 18

   "`committee <https://apps.usos.pwr.edu.pl/developers/api/services/committees/#committee>`__",":py:meth:`committee_service.get_committee <usos_api.services.CommitteeService.get_committee>`","beta, 43 / 45"
   "`committees_index <https://apps.usos.pwr.edu.pl/developers/api/services/committees/#committees_index>`__",":py:meth:`committee_service.get_committees <usos_api.services.CommitteeService.get_committees>`","beta, 43 / 45"
   "`function <https://apps.usos.pwr.edu.pl/developers/api/services/committees/#function>`__",":py:meth:`committee_service.get_function <usos_api.services.CommitteeService.get_function>`","beta, 43 / 45"
   "`member <https://apps.usos.pwr.edu.pl/developers/api/services/committees/#member>`__","","administrator, beta, 43 / 45"

courses
-------

.. csv-table::
   :header: Method, Function, Notes
   :widths: 28 54 18

   "`classtype <https://apps.usos.pwr.edu.pl/developers/api/services/courses/#classtype>`__",":py:meth:`course_service.get_class_type <usos_api.services.CourseService.get_class_type>`",""
   "`classtypes_index <https://apps.usos.pwr.edu.pl/developers/api/services/courses/#classtypes_index>`__",":py:meth:`course_service.get_class_types_index <usos_api.services.CourseService.get_class_types_index>`",""
   "`coordinator <https://apps.usos.pwr.edu.pl/developers/api/services/courses/#coordinator>`__",":py:meth:`course_service.get_coordinated_course_editions <usos_api.services.CourseService.get_coordinated_course_editions>`",""
   "`course <https://apps.usos.pwr.edu.pl/developers/api/services/courses/#course>`__",":py:meth:`course_service.get_course <usos_api.services.CourseService.get_course>`",""
   "`course2 <https://apps.usos.pwr.edu.pl/developers/api/services/courses/#course2>`__","",""
   "`course_edition <https://apps.usos.pwr.edu.pl/developers/api/services/courses/#course_edition>`__",":py:meth:`course_service.get_course_edition <usos_api.services.CourseService.get_course_edition>`",""
   "`course_edition2 <https://apps.usos.pwr.edu.pl/developers/api/services/courses/#course_edition2>`__",":py:meth:`course_service.get_course_edition_with_units <usos_api.services.CourseService.get_course_edition_with_units>`",""
   "`course_unit <https://apps.usos.pwr.edu.pl/developers/api/services/courses/#course_unit>`__",":py:meth:`course_service.get_course_unit_with_groups <usos_api.services.CourseService.get_course_unit_with_groups>`",""
   "`courses <https://apps.usos.pwr.edu.pl/developers/api/services/courses/#courses>`__",":py:meth:`course_service.get_courses <usos_api.services.CourseService.get_courses>`",""
   "`is_coordinator <https://apps.usos.pwr.edu.pl/developers/api/services/courses/#is_coordinator>`__",":py:meth:`course_service.is_coordinator <usos_api.services.CourseService.is_coordinator>`",""
   "`is_lecturer <https://apps.usos.pwr.edu.pl/developers/api/services/courses/#is_lecturer>`__",":py:meth:`course_service.is_lecturer <usos_api.services.CourseService.is_lecturer>`",""
   "`is_participant <https://apps.usos.pwr.edu.pl/developers/api/services/courses/#is_participant>`__",":py:meth:`course_service.is_participant <usos_api.services.CourseService.is_participant>`",""
   "`search <https://apps.usos.pwr.edu.pl/developers/api/services/courses/#search>`__",":py:meth:`course_service.search_courses <usos_api.services.CourseService.search_courses>`",""
   "`unit <https://apps.usos.pwr.edu.pl/developers/api/services/courses/#unit>`__",":py:meth:`course_service.get_course_unit <usos_api.services.CourseService.get_course_unit>`",""
   "`units <https://apps.usos.pwr.edu.pl/developers/api/services/courses/#units>`__",":py:meth:`course_service.get_course_units <usos_api.services.CourseService.get_course_units>`",""
   "`user <https://apps.usos.pwr.edu.pl/developers/api/services/courses/#user>`__",":py:meth:`course_service.get_user_course_editions <usos_api.services.CourseService.get_user_course_editions>`","beta"
   "`user_ects_points <https://apps.usos.pwr.edu.pl/developers/api/services/courses/#user_ects_points>`__",":py:meth:`course_service.get_user_courses_ects <usos_api.services.CourseService.get_user_courses_ects>`",""

credits
-------

.. csv-table::
   :header: Method, Function, Notes
   :widths: 28 54 18

   "`student_programme <https://apps.usos.pwr.edu.pl/developers/api/services/credits/#student_programme>`__","","administrator"
   "`used_sum <https://apps.usos.pwr.edu.pl/developers/api/services/credits/#used_sum>`__",":py:meth:`programme_service.get_used_credits <usos_api.services.ProgrammeService.get_used_credits>`",""

crstests
--------

.. csv-table::
   :header: Method, Function, Notes
   :widths: 28 54 18

   "`all_user_grades <https://apps.usos.pwr.edu.pl/developers/api/services/crstests/#all_user_grades>`__","","administrator, beta"
   "`all_user_points <https://apps.usos.pwr.edu.pl/developers/api/services/crstests/#all_user_points>`__","","administrator, beta"
   "`change_folder_node_permissions <https://apps.usos.pwr.edu.pl/developers/api/services/crstests/#change_folder_node_permissions>`__",":py:meth:`course_test_service.update_folder_permissions <usos_api.services.CourseTestService.update_folder_permissions>`","beta"
   "`change_folder_node_properties <https://apps.usos.pwr.edu.pl/developers/api/services/crstests/#change_folder_node_properties>`__",":py:meth:`course_test_service.update_folder <usos_api.services.CourseTestService.update_folder>`","beta"
   "`change_grade_node_permissions <https://apps.usos.pwr.edu.pl/developers/api/services/crstests/#change_grade_node_permissions>`__",":py:meth:`course_test_service.update_grade_node_permissions <usos_api.services.CourseTestService.update_grade_node_permissions>`","beta"
   "`change_grade_node_properties <https://apps.usos.pwr.edu.pl/developers/api/services/crstests/#change_grade_node_properties>`__",":py:meth:`course_test_service.update_grade_node <usos_api.services.CourseTestService.update_grade_node>`","beta"
   "`change_root_node_permissions <https://apps.usos.pwr.edu.pl/developers/api/services/crstests/#change_root_node_permissions>`__",":py:meth:`course_test_service.update_test_permissions <usos_api.services.CourseTestService.update_test_permissions>`","beta"
   "`change_root_node_properties <https://apps.usos.pwr.edu.pl/developers/api/services/crstests/#change_root_node_properties>`__",":py:meth:`course_test_service.update_test <usos_api.services.CourseTestService.update_test>`","beta"
   "`change_task_node_permissions <https://apps.usos.pwr.edu.pl/developers/api/services/crstests/#change_task_node_permissions>`__",":py:meth:`course_test_service.update_task_permissions <usos_api.services.CourseTestService.update_task_permissions>`","beta"
   "`change_task_node_properties <https://apps.usos.pwr.edu.pl/developers/api/services/crstests/#change_task_node_properties>`__",":py:meth:`course_test_service.update_task <usos_api.services.CourseTestService.update_task>`","beta"
   "`connect_template_to_course_edition <https://apps.usos.pwr.edu.pl/developers/api/services/crstests/#connect_template_to_course_edition>`__","","administrator, beta"
   "`course_test <https://apps.usos.pwr.edu.pl/developers/api/services/crstests/#course_test>`__",":py:meth:`course_test_service.get_test <usos_api.services.CourseTestService.get_test>`",""
   "`create_folder_node <https://apps.usos.pwr.edu.pl/developers/api/services/crstests/#create_folder_node>`__","","administrator, beta"
   "`create_grade_node <https://apps.usos.pwr.edu.pl/developers/api/services/crstests/#create_grade_node>`__","","administrator, beta"
   "`create_root_node <https://apps.usos.pwr.edu.pl/developers/api/services/crstests/#create_root_node>`__","","administrator, beta"
   "`create_task_node <https://apps.usos.pwr.edu.pl/developers/api/services/crstests/#create_task_node>`__","","administrator, beta"
   "`delete_subtree <https://apps.usos.pwr.edu.pl/developers/api/services/crstests/#delete_subtree>`__","","administrator, beta"
   "`duplicate_subtree <https://apps.usos.pwr.edu.pl/developers/api/services/crstests/#duplicate_subtree>`__","","administrator, beta"
   "`duplicate_tree <https://apps.usos.pwr.edu.pl/developers/api/services/crstests/#duplicate_tree>`__","","administrator, beta"
   "`examinee <https://apps.usos.pwr.edu.pl/developers/api/services/crstests/#examinee>`__",":py:meth:`course_test_service.get_tests_of_student <usos_api.services.CourseTestService.get_tests_of_student>`",""
   "`folder_node <https://apps.usos.pwr.edu.pl/developers/api/services/crstests/#folder_node>`__","","beta"
   "`folder_node_details <https://apps.usos.pwr.edu.pl/developers/api/services/crstests/#folder_node_details>`__",":py:meth:`course_test_service.get_folder_details <usos_api.services.CourseTestService.get_folder_details>`",""
   "`grade_node <https://apps.usos.pwr.edu.pl/developers/api/services/crstests/#grade_node>`__","","beta"
   "`grade_node_details <https://apps.usos.pwr.edu.pl/developers/api/services/crstests/#grade_node_details>`__",":py:meth:`course_test_service.get_grade_details <usos_api.services.CourseTestService.get_grade_details>`",""
   "`groups <https://apps.usos.pwr.edu.pl/developers/api/services/crstests/#groups>`__",":py:meth:`course_test_service.get_groups <usos_api.services.CourseTestService.get_groups>`","beta"
   "`lecturer <https://apps.usos.pwr.edu.pl/developers/api/services/crstests/#lecturer>`__","","beta"
   "`lecturer2 <https://apps.usos.pwr.edu.pl/developers/api/services/crstests/#lecturer2>`__",":py:meth:`course_test_service.get_lecturer_tests <usos_api.services.CourseTestService.get_lecturer_tests>`",""
   "`move_node <https://apps.usos.pwr.edu.pl/developers/api/services/crstests/#move_node>`__","","administrator, beta"
   "`node <https://apps.usos.pwr.edu.pl/developers/api/services/crstests/#node>`__","","deprecated"
   "`node2 <https://apps.usos.pwr.edu.pl/developers/api/services/crstests/#node2>`__",":py:meth:`course_test_service.get_node <usos_api.services.CourseTestService.get_node>`",""
   "`node_grades <https://apps.usos.pwr.edu.pl/developers/api/services/crstests/#node_grades>`__","","administrator, beta"
   "`node_points <https://apps.usos.pwr.edu.pl/developers/api/services/crstests/#node_points>`__","","administrator, beta"
   "`node_stats <https://apps.usos.pwr.edu.pl/developers/api/services/crstests/#node_stats>`__",":py:meth:`course_test_service.get_node_stats <usos_api.services.CourseTestService.get_node_stats>`",""
   "`participant <https://apps.usos.pwr.edu.pl/developers/api/services/crstests/#participant>`__","","beta"
   "`participant2 <https://apps.usos.pwr.edu.pl/developers/api/services/crstests/#participant2>`__",":py:meth:`course_test_service.get_student_tests <usos_api.services.CourseTestService.get_student_tests>`",""
   "`public_templates <https://apps.usos.pwr.edu.pl/developers/api/services/crstests/#public_templates>`__",":py:meth:`course_test_service.get_public_templates <usos_api.services.CourseTestService.get_public_templates>`","beta"
   "`root_node <https://apps.usos.pwr.edu.pl/developers/api/services/crstests/#root_node>`__","","beta"
   "`root_nodes <https://apps.usos.pwr.edu.pl/developers/api/services/crstests/#root_nodes>`__","","beta"
   "`student_grade <https://apps.usos.pwr.edu.pl/developers/api/services/crstests/#student_grade>`__",":py:meth:`course_test_service.get_grade <usos_api.services.CourseTestService.get_grade>`",""
   "`student_point <https://apps.usos.pwr.edu.pl/developers/api/services/crstests/#student_point>`__",":py:meth:`course_test_service.get_points <usos_api.services.CourseTestService.get_points>`",""
   "`subscribe <https://apps.usos.pwr.edu.pl/developers/api/services/crstests/#subscribe>`__",":py:meth:`course_test_service.subscribe <usos_api.services.CourseTestService.subscribe>`","beta"
   "`task_node <https://apps.usos.pwr.edu.pl/developers/api/services/crstests/#task_node>`__","","beta"
   "`task_node_details <https://apps.usos.pwr.edu.pl/developers/api/services/crstests/#task_node_details>`__",":py:meth:`course_test_service.get_task_details <usos_api.services.CourseTestService.get_task_details>`",""
   "`test_algorithm <https://apps.usos.pwr.edu.pl/developers/api/services/crstests/#test_algorithm>`__",":py:meth:`course_test_service.test_algorithm <usos_api.services.CourseTestService.test_algorithm>`","41 / 45"
   "`unsubscribe <https://apps.usos.pwr.edu.pl/developers/api/services/crstests/#unsubscribe>`__",":py:meth:`course_test_service.unsubscribe <usos_api.services.CourseTestService.unsubscribe>`","beta"
   "`update_grades <https://apps.usos.pwr.edu.pl/developers/api/services/crstests/#update_grades>`__",":py:meth:`course_test_service.update_grades <usos_api.services.CourseTestService.update_grades>`","beta"
   "`update_points <https://apps.usos.pwr.edu.pl/developers/api/services/crstests/#update_points>`__",":py:meth:`course_test_service.update_points <usos_api.services.CourseTestService.update_points>`","beta"
   "`user_grade <https://apps.usos.pwr.edu.pl/developers/api/services/crstests/#user_grade>`__","","beta"
   "`user_grade_modified <https://apps.usos.pwr.edu.pl/developers/api/services/crstests/#user_grade_modified>`__","","administrator, beta"
   "`user_grades <https://apps.usos.pwr.edu.pl/developers/api/services/crstests/#user_grades>`__",":py:meth:`course_test_service.get_grades_of_nodes <usos_api.services.CourseTestService.get_grades_of_nodes>`","beta"
   "`user_grades_modified <https://apps.usos.pwr.edu.pl/developers/api/services/crstests/#user_grades_modified>`__","","administrator, beta"
   "`user_point <https://apps.usos.pwr.edu.pl/developers/api/services/crstests/#user_point>`__","","beta"
   "`user_point_modified <https://apps.usos.pwr.edu.pl/developers/api/services/crstests/#user_point_modified>`__","","administrator, beta"
   "`user_points <https://apps.usos.pwr.edu.pl/developers/api/services/crstests/#user_points>`__",":py:meth:`course_test_service.get_points_of_nodes <usos_api.services.CourseTestService.get_points_of_nodes>`","beta"
   "`user_points_modified <https://apps.usos.pwr.edu.pl/developers/api/services/crstests/#user_points_modified>`__","","administrator, beta"

csgroups
--------

.. csv-table::
   :header: Method, Function, Notes
   :widths: 28 54 18

   "`create <https://apps.usos.pwr.edu.pl/developers/api/services/csgroups/#create>`__",":py:meth:`user_group_service.create_custom_group <usos_api.services.UserGroupService.create_custom_group>`","beta"
   "`custom_group <https://apps.usos.pwr.edu.pl/developers/api/services/csgroups/#custom_group>`__",":py:meth:`user_group_service.get_custom_group <usos_api.services.UserGroupService.get_custom_group>`","beta"
   "`custom_groups <https://apps.usos.pwr.edu.pl/developers/api/services/csgroups/#custom_groups>`__",":py:meth:`user_group_service.get_custom_groups <usos_api.services.UserGroupService.get_custom_groups>`","beta"
   "`delete <https://apps.usos.pwr.edu.pl/developers/api/services/csgroups/#delete>`__",":py:meth:`user_group_service.delete_custom_groups <usos_api.services.UserGroupService.delete_custom_groups>`","beta"
   "`update <https://apps.usos.pwr.edu.pl/developers/api/services/csgroups/#update>`__",":py:meth:`user_group_service.update_custom_group <usos_api.services.UserGroupService.update_custom_group>`","beta"
   "`user <https://apps.usos.pwr.edu.pl/developers/api/services/csgroups/#user>`__",":py:meth:`user_group_service.get_custom_groups_of_user <usos_api.services.UserGroupService.get_custom_groups_of_user>`","beta"

emrex
-----

.. csv-table::
   :header: Method, Function, Notes
   :widths: 28 54 18

   "`delete_elmo <https://apps.usos.pwr.edu.pl/developers/api/services/emrex/#delete_elmo>`__","","administrator, beta"
   "`get_elmo <https://apps.usos.pwr.edu.pl/developers/api/services/emrex/#get_elmo>`__","","administrator, beta"
   "`put_elmo <https://apps.usos.pwr.edu.pl/developers/api/services/emrex/#put_elmo>`__","","administrator, beta"
   "`save_as_document <https://apps.usos.pwr.edu.pl/developers/api/services/emrex/#save_as_document>`__","","administrator, beta"

events
------

.. csv-table::
   :header: Method, Function, Notes
   :widths: 28 54 18

   "`notifier_status <https://apps.usos.pwr.edu.pl/developers/api/services/events/#notifier_status>`__",":py:meth:`notification_service.get_notifier_status <usos_api.services.NotificationService.get_notifier_status>`","beta"
   "`register_fcm_token <https://apps.usos.pwr.edu.pl/developers/api/services/events/#register_fcm_token>`__",":py:meth:`notification_service.register_device <usos_api.services.NotificationService.register_device>`","beta"
   "`registered_fcm_tokens <https://apps.usos.pwr.edu.pl/developers/api/services/events/#registered_fcm_tokens>`__",":py:meth:`notification_service.get_devices <usos_api.services.NotificationService.get_devices>`","beta"
   "`subscribe_event <https://apps.usos.pwr.edu.pl/developers/api/services/events/#subscribe_event>`__",":py:meth:`notification_service.subscribe <usos_api.services.NotificationService.subscribe>`","beta"
   "`subscriptions <https://apps.usos.pwr.edu.pl/developers/api/services/events/#subscriptions>`__",":py:meth:`notification_service.get_subscriptions <usos_api.services.NotificationService.get_subscriptions>`","beta"
   "`test_my_fcm <https://apps.usos.pwr.edu.pl/developers/api/services/events/#test_my_fcm>`__",":py:meth:`notification_service.send_test_notification <usos_api.services.NotificationService.send_test_notification>`","beta"
   "`unsubscribe <https://apps.usos.pwr.edu.pl/developers/api/services/events/#unsubscribe>`__",":py:meth:`notification_service.unsubscribe <usos_api.services.NotificationService.unsubscribe>`","beta"

events2
-------

.. csv-table::
   :header: Method, Function, Notes
   :widths: 28 54 18

   "`add_recipient <https://apps.usos.pwr.edu.pl/developers/api/services/events2/#add_recipient>`__",":py:meth:`notification_service.add_recipient <usos_api.services.NotificationService.add_recipient>`",""
   "`delete_recipient <https://apps.usos.pwr.edu.pl/developers/api/services/events2/#delete_recipient>`__",":py:meth:`notification_service.delete_recipient <usos_api.services.NotificationService.delete_recipient>`",""
   "`delete_statement <https://apps.usos.pwr.edu.pl/developers/api/services/events2/#delete_statement>`__",":py:meth:`notification_service.delete_statement <usos_api.services.NotificationService.delete_statement>`",""
   "`distribution_channel <https://apps.usos.pwr.edu.pl/developers/api/services/events2/#distribution_channel>`__",":py:meth:`notification_service.get_distribution_channel <usos_api.services.NotificationService.get_distribution_channel>`",""
   "`event_channel <https://apps.usos.pwr.edu.pl/developers/api/services/events2/#event_channel>`__",":py:meth:`notification_service.get_event_channel <usos_api.services.NotificationService.get_event_channel>`",""
   "`event_channel_preference <https://apps.usos.pwr.edu.pl/developers/api/services/events2/#event_channel_preference>`__",":py:meth:`notification_service.get_event_channel_preference <usos_api.services.NotificationService.get_event_channel_preference>`",""
   "`event_preference <https://apps.usos.pwr.edu.pl/developers/api/services/events2/#event_preference>`__",":py:meth:`notification_service.get_user_preference <usos_api.services.NotificationService.get_user_preference>`",""
   "`event_type <https://apps.usos.pwr.edu.pl/developers/api/services/events2/#event_type>`__",":py:meth:`notification_service.get_event_type <usos_api.services.NotificationService.get_event_type>`",""
   "`event_type_schedule <https://apps.usos.pwr.edu.pl/developers/api/services/events2/#event_type_schedule>`__",":py:meth:`notification_service.get_event_type_schedule <usos_api.services.NotificationService.get_event_type_schedule>`",""
   "`event_types_index <https://apps.usos.pwr.edu.pl/developers/api/services/events2/#event_types_index>`__",":py:meth:`notification_service.get_event_types_index <usos_api.services.NotificationService.get_event_types_index>`",""
   "`generate_one_time_code <https://apps.usos.pwr.edu.pl/developers/api/services/events2/#generate_one_time_code>`__","",""
   "`generate_one_time_code2 <https://apps.usos.pwr.edu.pl/developers/api/services/events2/#generate_one_time_code2>`__",":py:meth:`notification_service.send_one_time_code <usos_api.services.NotificationService.send_one_time_code>`",""
   "`latest_notifications <https://apps.usos.pwr.edu.pl/developers/api/services/events2/#latest_notifications>`__",":py:meth:`notification_service.get_latest_notifications <usos_api.services.NotificationService.get_latest_notifications>`",""
   "`notification_channels_index <https://apps.usos.pwr.edu.pl/developers/api/services/events2/#notification_channels_index>`__",":py:meth:`notification_service.get_channels_index <usos_api.services.NotificationService.get_channels_index>`",""
   "`notifications_schedule <https://apps.usos.pwr.edu.pl/developers/api/services/events2/#notifications_schedule>`__",":py:meth:`notification_service.get_schedule <usos_api.services.NotificationService.get_schedule>`",""
   "`notifications_schedule_index <https://apps.usos.pwr.edu.pl/developers/api/services/events2/#notifications_schedule_index>`__",":py:meth:`notification_service.get_schedules_index <usos_api.services.NotificationService.get_schedules_index>`",""
   "`personalized_statements <https://apps.usos.pwr.edu.pl/developers/api/services/events2/#personalized_statements>`__",":py:meth:`notification_service.get_statements <usos_api.services.NotificationService.get_statements>`",""
   "`search_statements <https://apps.usos.pwr.edu.pl/developers/api/services/events2/#search_statements>`__",":py:meth:`notification_service.search_statements <usos_api.services.NotificationService.search_statements>`",""
   "`send_notification <https://apps.usos.pwr.edu.pl/developers/api/services/events2/#send_notification>`__","","administrator"
   "`statement <https://apps.usos.pwr.edu.pl/developers/api/services/events2/#statement>`__",":py:meth:`notification_service.get_statement <usos_api.services.NotificationService.get_statement>`",""
   "`update_event_channel <https://apps.usos.pwr.edu.pl/developers/api/services/events2/#update_event_channel>`__","",""
   "`update_event_schedule <https://apps.usos.pwr.edu.pl/developers/api/services/events2/#update_event_schedule>`__","",""
   "`update_event_type <https://apps.usos.pwr.edu.pl/developers/api/services/events2/#update_event_type>`__","",""
   "`update_statement <https://apps.usos.pwr.edu.pl/developers/api/services/events2/#update_statement>`__","",""
   "`update_user_preference <https://apps.usos.pwr.edu.pl/developers/api/services/events2/#update_user_preference>`__","",""
   "`user_preferences <https://apps.usos.pwr.edu.pl/developers/api/services/events2/#user_preferences>`__",":py:meth:`notification_service.get_user_preferences <usos_api.services.NotificationService.get_user_preferences>`",""
   "`validate_one_time_code <https://apps.usos.pwr.edu.pl/developers/api/services/events2/#validate_one_time_code>`__",":py:meth:`notification_service.check_one_time_code <usos_api.services.NotificationService.check_one_time_code>`",""

examrep
-------

.. csv-table::
   :header: Method, Function, Notes
   :widths: 28 54 18

   "`course_edition <https://apps.usos.pwr.edu.pl/developers/api/services/examrep/#course_edition>`__",":py:meth:`exam_report_service.get_course_edition_exam_report <usos_api.services.ExamReportService.get_course_edition_exam_report>`","deprecated"
   "`course_edition2 <https://apps.usos.pwr.edu.pl/developers/api/services/examrep/#course_edition2>`__",":py:meth:`exam_report_service.get_course_edition_exam_reports <usos_api.services.ExamReportService.get_course_edition_exam_reports>`",""
   "`exam <https://apps.usos.pwr.edu.pl/developers/api/services/examrep/#exam>`__",":py:meth:`exam_report_service.get_legacy_exam_report <usos_api.services.ExamReportService.get_legacy_exam_report>`",""
   "`exam_session <https://apps.usos.pwr.edu.pl/developers/api/services/examrep/#exam_session>`__",":py:meth:`exam_report_service.get_legacy_exam_session <usos_api.services.ExamReportService.get_legacy_exam_session>`",""
   "`user <https://apps.usos.pwr.edu.pl/developers/api/services/examrep/#user>`__",":py:meth:`exam_report_service.get_legacy_user_exam_reports <usos_api.services.ExamReportService.get_legacy_user_exam_reports>`",""
   "`user2 <https://apps.usos.pwr.edu.pl/developers/api/services/examrep/#user2>`__",":py:meth:`exam_report_service.get_raw_user_exam_reports <usos_api.services.ExamReportService.get_raw_user_exam_reports>`",""

examrep2
--------

.. csv-table::
   :header: Method, Function, Notes
   :widths: 28 54 18

   "`class_group <https://apps.usos.pwr.edu.pl/developers/api/services/examrep2/#class_group>`__",":py:meth:`exam_report_service.get_class_group <usos_api.services.ExamReportService.get_class_group>`",""
   "`examinee <https://apps.usos.pwr.edu.pl/developers/api/services/examrep2/#examinee>`__",":py:meth:`exam_report_service.get_examinee_exam_reports <usos_api.services.ExamReportService.get_examinee_exam_reports>`",""
   "`examrep <https://apps.usos.pwr.edu.pl/developers/api/services/examrep2/#examrep>`__",":py:meth:`exam_report_service.get_exam_report <usos_api.services.ExamReportService.get_exam_report>`",""
   "`examrep_session <https://apps.usos.pwr.edu.pl/developers/api/services/examrep2/#examrep_session>`__",":py:meth:`exam_report_service.get_exam_report_session <usos_api.services.ExamReportService.get_exam_report_session>`",""
   "`examrep_session_access <https://apps.usos.pwr.edu.pl/developers/api/services/examrep2/#examrep_session_access>`__",":py:meth:`exam_report_service.get_exam_report_session_access <usos_api.services.ExamReportService.get_exam_report_session_access>`",""
   "`examrep_type <https://apps.usos.pwr.edu.pl/developers/api/services/examrep2/#examrep_type>`__",":py:meth:`exam_report_service.get_exam_report_type <usos_api.services.ExamReportService.get_exam_report_type>`",""
   "`grade_type <https://apps.usos.pwr.edu.pl/developers/api/services/examrep2/#grade_type>`__",":py:meth:`exam_report_service.get_grade_type <usos_api.services.ExamReportService.get_grade_type>`",""
   "`grade_value <https://apps.usos.pwr.edu.pl/developers/api/services/examrep2/#grade_value>`__",":py:meth:`exam_report_service.get_grade_value <usos_api.services.ExamReportService.get_grade_value>`",""
   "`grader <https://apps.usos.pwr.edu.pl/developers/api/services/examrep2/#grader>`__",":py:meth:`exam_report_service.get_grader_exam_reports <usos_api.services.ExamReportService.get_grader_exam_reports>`",""
   "`student_grade <https://apps.usos.pwr.edu.pl/developers/api/services/examrep2/#student_grade>`__",":py:meth:`exam_report_service.get_student_grade <usos_api.services.ExamReportService.get_student_grade>`",""
   "`student_grades <https://apps.usos.pwr.edu.pl/developers/api/services/examrep2/#student_grades>`__",":py:meth:`exam_report_service.get_student_grades <usos_api.services.ExamReportService.get_student_grades>`",""
   "`update_student_grade <https://apps.usos.pwr.edu.pl/developers/api/services/examrep2/#update_student_grade>`__",":py:meth:`exam_report_service.update_student_grade <usos_api.services.ExamReportService.update_student_grade>`","beta"
   "`user_grade <https://apps.usos.pwr.edu.pl/developers/api/services/examrep2/#user_grade>`__",":py:meth:`exam_report_service.get_user_grade <usos_api.services.ExamReportService.get_user_grade>`",""

exams
-----

.. csv-table::
   :header: Method, Function, Notes
   :widths: 28 54 18

   "`active_examination_sessions <https://apps.usos.pwr.edu.pl/developers/api/services/exams/#active_examination_sessions>`__","","administrator, beta"
   "`administrator <https://apps.usos.pwr.edu.pl/developers/api/services/exams/#administrator>`__",":py:meth:`exam_service.get_administered_sessions <usos_api.services.ExamService.get_administered_sessions>`","beta"
   "`batch_register_exam <https://apps.usos.pwr.edu.pl/developers/api/services/exams/#batch_register_exam>`__","","administrator, beta"
   "`batch_registration <https://apps.usos.pwr.edu.pl/developers/api/services/exams/#batch_registration>`__","","administrator, beta"
   "`batch_unregister_exam <https://apps.usos.pwr.edu.pl/developers/api/services/exams/#batch_unregister_exam>`__","","administrator, beta"
   "`condition <https://apps.usos.pwr.edu.pl/developers/api/services/exams/#condition>`__",":py:meth:`exam_service.get_admission_condition <usos_api.services.ExamService.get_admission_condition>`","beta"
   "`exam <https://apps.usos.pwr.edu.pl/developers/api/services/exams/#exam>`__",":py:meth:`exam_service.get_exam <usos_api.services.ExamService.get_exam>`","beta"
   "`exam_group <https://apps.usos.pwr.edu.pl/developers/api/services/exams/#exam_group>`__",":py:meth:`exam_service.get_exam_group_with_attendees <usos_api.services.ExamService.get_exam_group_with_attendees>`","beta"
   "`examination_session <https://apps.usos.pwr.edu.pl/developers/api/services/exams/#examination_session>`__",":py:meth:`exam_service.get_examination_session <usos_api.services.ExamService.get_examination_session>`","beta"
   "`examination_sessions <https://apps.usos.pwr.edu.pl/developers/api/services/exams/#examination_sessions>`__",":py:meth:`exam_service.get_examination_sessions <usos_api.services.ExamService.get_examination_sessions>`","beta"
   "`exams <https://apps.usos.pwr.edu.pl/developers/api/services/exams/#exams>`__",":py:meth:`exam_service.get_exams <usos_api.services.ExamService.get_exams>`","beta"
   "`faculty_examination_sessions <https://apps.usos.pwr.edu.pl/developers/api/services/exams/#faculty_examination_sessions>`__","","administrator, beta"
   "`group <https://apps.usos.pwr.edu.pl/developers/api/services/exams/#group>`__",":py:meth:`exam_service.get_exam_group <usos_api.services.ExamService.get_exam_group>`","beta"
   "`search_exams_registrations <https://apps.usos.pwr.edu.pl/developers/api/services/exams/#search_exams_registrations>`__",":py:meth:`exam_service.search_exams <usos_api.services.ExamService.search_exams>`","beta"
   "`slot <https://apps.usos.pwr.edu.pl/developers/api/services/exams/#slot>`__",":py:meth:`exam_service.get_exam_slot <usos_api.services.ExamService.get_exam_slot>`","beta"
   "`student_exams <https://apps.usos.pwr.edu.pl/developers/api/services/exams/#student_exams>`__",":py:meth:`exam_service.get_student_exams <usos_api.services.ExamService.get_student_exams>`","beta"
   "`user <https://apps.usos.pwr.edu.pl/developers/api/services/exams/#user>`__","","administrator, beta"

fac
---

.. csv-table::
   :header: Method, Function, Notes
   :widths: 28 54 18

   "`factsheet_get <https://apps.usos.pwr.edu.pl/developers/api/services/fac/#factsheet_get>`__",":py:meth:`faculty_service.get_factsheet <usos_api.services.FacultyService.get_factsheet>`",""
   "`faculties <https://apps.usos.pwr.edu.pl/developers/api/services/fac/#faculties>`__",":py:meth:`faculty_service.get_faculties <usos_api.services.FacultyService.get_faculties>`",""
   "`faculty <https://apps.usos.pwr.edu.pl/developers/api/services/fac/#faculty>`__",":py:meth:`faculty_service.get_faculty <usos_api.services.FacultyService.get_faculty>`",""
   "`resolve_facpattern <https://apps.usos.pwr.edu.pl/developers/api/services/fac/#resolve_facpattern>`__",":py:meth:`faculty_service.resolve_faculty_pattern <usos_api.services.FacultyService.resolve_faculty_pattern>`",""
   "`search <https://apps.usos.pwr.edu.pl/developers/api/services/fac/#search>`__",":py:meth:`faculty_service.search_faculties <usos_api.services.FacultyService.search_faculties>`",""
   "`subfaculties_deep <https://apps.usos.pwr.edu.pl/developers/api/services/fac/#subfaculties_deep>`__",":py:meth:`faculty_service.get_subfaculty_ids <usos_api.services.FacultyService.get_subfaculty_ids>`",""

facperms
--------

.. csv-table::
   :header: Method, Function, Notes
   :widths: 28 54 18

   "`delete <https://apps.usos.pwr.edu.pl/developers/api/services/facperms/#delete>`__","","administrator, beta"
   "`effective_fac_ids <https://apps.usos.pwr.edu.pl/developers/api/services/facperms/#effective_fac_ids>`__","","administrator, beta"
   "`fpclass <https://apps.usos.pwr.edu.pl/developers/api/services/facperms/#fpclass>`__",":py:meth:`faculty_service.get_permission <usos_api.services.FacultyService.get_permission>`","beta"
   "`fpclass_index <https://apps.usos.pwr.edu.pl/developers/api/services/facperms/#fpclass_index>`__",":py:meth:`faculty_service.get_permissions_index <usos_api.services.FacultyService.get_permissions_index>`","beta"
   "`fpclasses <https://apps.usos.pwr.edu.pl/developers/api/services/facperms/#fpclasses>`__",":py:meth:`faculty_service.get_permissions <usos_api.services.FacultyService.get_permissions>`","beta"
   "`has_facperm <https://apps.usos.pwr.edu.pl/developers/api/services/facperms/#has_facperm>`__",":py:meth:`faculty_service.has_permission <usos_api.services.FacultyService.has_permission>`","beta"
   "`replace <https://apps.usos.pwr.edu.pl/developers/api/services/facperms/#replace>`__","","administrator, beta"
   "`select <https://apps.usos.pwr.edu.pl/developers/api/services/facperms/#select>`__","","administrator, beta"

fileshare
---------

.. csv-table::
   :header: Method, Function, Notes
   :widths: 28 54 18

   "`create_link <https://apps.usos.pwr.edu.pl/developers/api/services/fileshare/#create_link>`__","","administrator"
   "`parse_link <https://apps.usos.pwr.edu.pl/developers/api/services/fileshare/#parse_link>`__",":py:meth:`file_service.parse_link <usos_api.services.FileService.parse_link>`",""
   "`set_404 <https://apps.usos.pwr.edu.pl/developers/api/services/fileshare/#set_404>`__","","administrator"

geo
---

.. csv-table::
   :header: Method, Function, Notes
   :widths: 28 54 18

   "`building <https://apps.usos.pwr.edu.pl/developers/api/services/geo/#building>`__","","deprecated"
   "`building2 <https://apps.usos.pwr.edu.pl/developers/api/services/geo/#building2>`__",":py:meth:`building_service.get_building <usos_api.services.BuildingService.get_building>`",""
   "`building_index <https://apps.usos.pwr.edu.pl/developers/api/services/geo/#building_index>`__",":py:meth:`building_service.get_buildings_index <usos_api.services.BuildingService.get_buildings_index>`",""
   "`buildings <https://apps.usos.pwr.edu.pl/developers/api/services/geo/#buildings>`__","","deprecated"
   "`buildings2 <https://apps.usos.pwr.edu.pl/developers/api/services/geo/#buildings2>`__",":py:meth:`building_service.get_buildings <usos_api.services.BuildingService.get_buildings>`",""
   "`room <https://apps.usos.pwr.edu.pl/developers/api/services/geo/#room>`__",":py:meth:`building_service.get_room <usos_api.services.BuildingService.get_room>`",""
   "`rooms <https://apps.usos.pwr.edu.pl/developers/api/services/geo/#rooms>`__",":py:meth:`building_service.get_rooms <usos_api.services.BuildingService.get_rooms>`",""
   "`staticmap <https://apps.usos.pwr.edu.pl/developers/api/services/geo/#staticmap>`__","","administrator, beta"

grades
------

.. csv-table::
   :header: Method, Function, Notes
   :widths: 28 54 18

   "`course_edition <https://apps.usos.pwr.edu.pl/developers/api/services/grades/#course_edition>`__","","deprecated"
   "`course_edition2 <https://apps.usos.pwr.edu.pl/developers/api/services/grades/#course_edition2>`__",":py:meth:`grade_service.get_course_edition_grades <usos_api.services.GradeService.get_course_edition_grades>`",""
   "`exam <https://apps.usos.pwr.edu.pl/developers/api/services/grades/#exam>`__",":py:meth:`grade_service.get_exam_grades <usos_api.services.GradeService.get_exam_grades>`",""
   "`grade <https://apps.usos.pwr.edu.pl/developers/api/services/grades/#grade>`__",":py:meth:`grade_service.get_grade <usos_api.services.GradeService.get_grade>`",""
   "`grade_type <https://apps.usos.pwr.edu.pl/developers/api/services/grades/#grade_type>`__",":py:meth:`grade_service.get_grade_type <usos_api.services.GradeService.get_grade_type>`",""
   "`grade_type_index <https://apps.usos.pwr.edu.pl/developers/api/services/grades/#grade_type_index>`__",":py:meth:`grade_service.get_grade_types_index <usos_api.services.GradeService.get_grade_types_index>`",""
   "`grade_types <https://apps.usos.pwr.edu.pl/developers/api/services/grades/#grade_types>`__",":py:meth:`grade_service.get_grade_types <usos_api.services.GradeService.get_grade_types>`",""
   "`latest <https://apps.usos.pwr.edu.pl/developers/api/services/grades/#latest>`__",":py:meth:`grade_service.get_latest_grades <usos_api.services.GradeService.get_latest_grades>`",""
   "`terms <https://apps.usos.pwr.edu.pl/developers/api/services/grades/#terms>`__","","deprecated"
   "`terms2 <https://apps.usos.pwr.edu.pl/developers/api/services/grades/#terms2>`__",":py:meth:`grade_service.get_grades_by_terms <usos_api.services.GradeService.get_grades_by_terms>`",""
   "`update_grade <https://apps.usos.pwr.edu.pl/developers/api/services/grades/#update_grade>`__","","administrator, beta"

groups
------

.. csv-table::
   :header: Method, Function, Notes
   :widths: 28 54 18

   "`class_group <https://apps.usos.pwr.edu.pl/developers/api/services/groups/#class_group>`__",":py:meth:`group_service.get_class_group <usos_api.services.GroupService.get_class_group>`",""
   "`common_groups <https://apps.usos.pwr.edu.pl/developers/api/services/groups/#common_groups>`__",":py:meth:`group_service.get_common_groups <usos_api.services.GroupService.get_common_groups>`","beta"
   "`group <https://apps.usos.pwr.edu.pl/developers/api/services/groups/#group>`__",":py:meth:`group_service.get_group_by_id <usos_api.services.GroupService.get_group_by_id>`",""
   "`groups <https://apps.usos.pwr.edu.pl/developers/api/services/groups/#groups>`__",":py:meth:`group_service.get_groups_by_ids <usos_api.services.GroupService.get_groups_by_ids>`",""
   "`is_lecturer <https://apps.usos.pwr.edu.pl/developers/api/services/groups/#is_lecturer>`__",":py:meth:`group_service.is_lecturer <usos_api.services.GroupService.is_lecturer>`",""
   "`is_participant <https://apps.usos.pwr.edu.pl/developers/api/services/groups/#is_participant>`__",":py:meth:`group_service.is_participant <usos_api.services.GroupService.is_participant>`",""
   "`lecturer <https://apps.usos.pwr.edu.pl/developers/api/services/groups/#lecturer>`__",":py:meth:`group_service.get_groups_for_lecturer <usos_api.services.GroupService.get_groups_for_lecturer>`",""
   "`participant <https://apps.usos.pwr.edu.pl/developers/api/services/groups/#participant>`__",":py:meth:`group_service.get_groups_for_participant <usos_api.services.GroupService.get_groups_for_participant>`",""
   "`user <https://apps.usos.pwr.edu.pl/developers/api/services/groups/#user>`__",":py:meth:`group_service.get_groups_for_user <usos_api.services.GroupService.get_groups_for_user>`",""

guide
-----

.. csv-table::
   :header: Method, Function, Notes
   :widths: 28 54 18

   "`chapter <https://apps.usos.pwr.edu.pl/developers/api/services/guide/#chapter>`__",":py:meth:`guide_service.get_chapter <usos_api.services.GuideService.get_chapter>`","beta"
   "`chapters <https://apps.usos.pwr.edu.pl/developers/api/services/guide/#chapters>`__",":py:meth:`guide_service.get_chapters <usos_api.services.GuideService.get_chapters>`","beta"
   "`entries <https://apps.usos.pwr.edu.pl/developers/api/services/guide/#entries>`__",":py:meth:`guide_service.get_entries <usos_api.services.GuideService.get_entries>`","beta"
   "`entry <https://apps.usos.pwr.edu.pl/developers/api/services/guide/#entry>`__",":py:meth:`guide_service.get_entry <usos_api.services.GuideService.get_entry>`","beta"
   "`guide <https://apps.usos.pwr.edu.pl/developers/api/services/guide/#guide>`__",":py:meth:`guide_service.get_guide <usos_api.services.GuideService.get_guide>`","beta"
   "`page <https://apps.usos.pwr.edu.pl/developers/api/services/guide/#page>`__",":py:meth:`guide_service.get_page <usos_api.services.GuideService.get_page>`","beta"
   "`pages <https://apps.usos.pwr.edu.pl/developers/api/services/guide/#pages>`__",":py:meth:`guide_service.get_pages <usos_api.services.GuideService.get_pages>`","beta"

housing
-------

.. csv-table::
   :header: Method, Function, Notes
   :widths: 28 54 18

   "`allocation_period <https://apps.usos.pwr.edu.pl/developers/api/services/housing/#allocation_period>`__",":py:meth:`housing_service.get_allocation_period <usos_api.services.HousingService.get_allocation_period>`","beta"
   "`allocation_period_index <https://apps.usos.pwr.edu.pl/developers/api/services/housing/#allocation_period_index>`__",":py:meth:`housing_service.get_allocation_periods_index <usos_api.services.HousingService.get_allocation_periods_index>`","beta"
   "`allocation_periods <https://apps.usos.pwr.edu.pl/developers/api/services/housing/#allocation_periods>`__",":py:meth:`housing_service.get_allocation_periods <usos_api.services.HousingService.get_allocation_periods>`","beta"
   "`assignment <https://apps.usos.pwr.edu.pl/developers/api/services/housing/#assignment>`__",":py:meth:`housing_service.get_assignment <usos_api.services.HousingService.get_assignment>`","beta"
   "`assignment_extend <https://apps.usos.pwr.edu.pl/developers/api/services/housing/#assignment_extend>`__",":py:meth:`housing_service.extend_assignment <usos_api.services.HousingService.extend_assignment>`","beta"
   "`assignments <https://apps.usos.pwr.edu.pl/developers/api/services/housing/#assignments>`__",":py:meth:`housing_service.get_assignments <usos_api.services.HousingService.get_assignments>`","beta"
   "`check_in <https://apps.usos.pwr.edu.pl/developers/api/services/housing/#check_in>`__",":py:meth:`housing_service.check_in <usos_api.services.HousingService.check_in>`","beta"
   "`check_out <https://apps.usos.pwr.edu.pl/developers/api/services/housing/#check_out>`__",":py:meth:`housing_service.check_out <usos_api.services.HousingService.check_out>`","beta"
   "`dormitories <https://apps.usos.pwr.edu.pl/developers/api/services/housing/#dormitories>`__",":py:meth:`housing_service.get_dormitories <usos_api.services.HousingService.get_dormitories>`","beta"
   "`dormitory <https://apps.usos.pwr.edu.pl/developers/api/services/housing/#dormitory>`__",":py:meth:`housing_service.get_dormitory <usos_api.services.HousingService.get_dormitory>`","beta"
   "`dormitory_index <https://apps.usos.pwr.edu.pl/developers/api/services/housing/#dormitory_index>`__",":py:meth:`housing_service.get_dormitories_index <usos_api.services.HousingService.get_dormitories_index>`","beta"
   "`dormitory_user <https://apps.usos.pwr.edu.pl/developers/api/services/housing/#dormitory_user>`__",":py:meth:`housing_service.get_user <usos_api.services.HousingService.get_user>`","beta"
   "`dormitory_users <https://apps.usos.pwr.edu.pl/developers/api/services/housing/#dormitory_users>`__",":py:meth:`housing_service.get_users <usos_api.services.HousingService.get_users>`","beta"
   "`dormroom <https://apps.usos.pwr.edu.pl/developers/api/services/housing/#dormroom>`__",":py:meth:`housing_service.get_room <usos_api.services.HousingService.get_room>`","beta"
   "`dormroom_type <https://apps.usos.pwr.edu.pl/developers/api/services/housing/#dormroom_type>`__",":py:meth:`housing_service.get_room_type <usos_api.services.HousingService.get_room_type>`","beta"
   "`dormroom_type_index <https://apps.usos.pwr.edu.pl/developers/api/services/housing/#dormroom_type_index>`__",":py:meth:`housing_service.get_room_types_index <usos_api.services.HousingService.get_room_types_index>`","beta"
   "`dormroom_types <https://apps.usos.pwr.edu.pl/developers/api/services/housing/#dormroom_types>`__",":py:meth:`housing_service.get_room_types <usos_api.services.HousingService.get_room_types>`","beta"
   "`dormrooms <https://apps.usos.pwr.edu.pl/developers/api/services/housing/#dormrooms>`__",":py:meth:`housing_service.get_rooms <usos_api.services.HousingService.get_rooms>`","beta"
   "`residence <https://apps.usos.pwr.edu.pl/developers/api/services/housing/#residence>`__",":py:meth:`housing_service.get_residence <usos_api.services.HousingService.get_residence>`","beta"
   "`residences <https://apps.usos.pwr.edu.pl/developers/api/services/housing/#residences>`__",":py:meth:`housing_service.get_residences <usos_api.services.HousingService.get_residences>`","beta"
   "`resident_type <https://apps.usos.pwr.edu.pl/developers/api/services/housing/#resident_type>`__",":py:meth:`housing_service.get_resident_type <usos_api.services.HousingService.get_resident_type>`","beta"
   "`resident_type_index <https://apps.usos.pwr.edu.pl/developers/api/services/housing/#resident_type_index>`__",":py:meth:`housing_service.get_resident_types_index <usos_api.services.HousingService.get_resident_types_index>`","beta"
   "`resident_types <https://apps.usos.pwr.edu.pl/developers/api/services/housing/#resident_types>`__",":py:meth:`housing_service.get_resident_types <usos_api.services.HousingService.get_resident_types>`","beta"
   "`unused_assignment_ids <https://apps.usos.pwr.edu.pl/developers/api/services/housing/#unused_assignment_ids>`__",":py:meth:`housing_service.get_unused_assignment_ids <usos_api.services.HousingService.get_unused_assignment_ids>`","beta"

instaddr
--------

.. csv-table::
   :header: Method, Function, Notes
   :widths: 28 54 18

   "`all <https://apps.usos.pwr.edu.pl/developers/api/services/instaddr/#all>`__","","administrator, beta"
   "`create <https://apps.usos.pwr.edu.pl/developers/api/services/instaddr/#create>`__","","administrator, beta"
   "`delete <https://apps.usos.pwr.edu.pl/developers/api/services/instaddr/#delete>`__","","administrator, beta"
   "`inst_address <https://apps.usos.pwr.edu.pl/developers/api/services/instaddr/#inst_address>`__",":py:meth:`mail_service.get_institutional_address <usos_api.services.MailService.get_institutional_address>`","beta"
   "`inst_addresses <https://apps.usos.pwr.edu.pl/developers/api/services/instaddr/#inst_addresses>`__","","administrator, beta"
   "`update <https://apps.usos.pwr.edu.pl/developers/api/services/instaddr/#update>`__","","administrator, beta"
   "`update_user <https://apps.usos.pwr.edu.pl/developers/api/services/instaddr/#update_user>`__","","administrator, beta"
   "`user <https://apps.usos.pwr.edu.pl/developers/api/services/instaddr/#user>`__","","administrator, beta"

internships
-----------

.. csv-table::
   :header: Method, Function, Notes
   :widths: 28 54 18

   "`create_company <https://apps.usos.pwr.edu.pl/developers/api/services/internships/#create_company>`__","","administrator, beta"
   "`update_company <https://apps.usos.pwr.edu.pl/developers/api/services/internships/#update_company>`__","","administrator, beta"

mailclient
----------

.. csv-table::
   :header: Method, Function, Notes
   :widths: 28 54 18

   "`attachment <https://apps.usos.pwr.edu.pl/developers/api/services/mailclient/#attachment>`__",":py:meth:`mail_service.get_attachment <usos_api.services.MailService.get_attachment>`",""
   "`attachments <https://apps.usos.pwr.edu.pl/developers/api/services/mailclient/#attachments>`__",":py:meth:`mail_service.get_attachments <usos_api.services.MailService.get_attachments>`",""
   "`case_category <https://apps.usos.pwr.edu.pl/developers/api/services/mailclient/#case_category>`__",":py:meth:`mail_service.get_case_category <usos_api.services.MailService.get_case_category>`",""
   "`cases_categories <https://apps.usos.pwr.edu.pl/developers/api/services/mailclient/#cases_categories>`__",":py:meth:`mail_service.get_case_addresses <usos_api.services.MailService.get_case_addresses>`",""
   "`copy_message <https://apps.usos.pwr.edu.pl/developers/api/services/mailclient/#copy_message>`__",":py:meth:`mail_service.copy_message <usos_api.services.MailService.copy_message>`",""
   "`create_and_send_message <https://apps.usos.pwr.edu.pl/developers/api/services/mailclient/#create_and_send_message>`__",":py:meth:`mail_service.create_and_send_message <usos_api.services.MailService.create_and_send_message>`",""
   "`create_message <https://apps.usos.pwr.edu.pl/developers/api/services/mailclient/#create_message>`__",":py:meth:`mail_service.create_message <usos_api.services.MailService.create_message>`",""
   "`delete_attachments <https://apps.usos.pwr.edu.pl/developers/api/services/mailclient/#delete_attachments>`__",":py:meth:`mail_service.delete_attachments <usos_api.services.MailService.delete_attachments>`",""
   "`delete_messages <https://apps.usos.pwr.edu.pl/developers/api/services/mailclient/#delete_messages>`__",":py:meth:`mail_service.delete_messages <usos_api.services.MailService.delete_messages>`",""
   "`message <https://apps.usos.pwr.edu.pl/developers/api/services/mailclient/#message>`__",":py:meth:`mail_service.get_message <usos_api.services.MailService.get_message>`",""
   "`message_address_limit <https://apps.usos.pwr.edu.pl/developers/api/services/mailclient/#message_address_limit>`__",":py:meth:`mail_service.get_recipients_limit <usos_api.services.MailService.get_recipients_limit>`",""
   "`messages <https://apps.usos.pwr.edu.pl/developers/api/services/mailclient/#messages>`__",":py:meth:`mail_service.get_messages <usos_api.services.MailService.get_messages>`",""
   "`put_attachment <https://apps.usos.pwr.edu.pl/developers/api/services/mailclient/#put_attachment>`__",":py:meth:`mail_service.add_attachment <usos_api.services.MailService.add_attachment>`",""
   "`recipients <https://apps.usos.pwr.edu.pl/developers/api/services/mailclient/#recipients>`__",":py:meth:`mail_service.get_recipients <usos_api.services.MailService.get_recipients>`",""
   "`recipients_group <https://apps.usos.pwr.edu.pl/developers/api/services/mailclient/#recipients_group>`__",":py:meth:`mail_service.get_recipients_group <usos_api.services.MailService.get_recipients_group>`",""
   "`refresh_recipients <https://apps.usos.pwr.edu.pl/developers/api/services/mailclient/#refresh_recipients>`__",":py:meth:`mail_service.refresh_recipients <usos_api.services.MailService.refresh_recipients>`",""
   "`retry_send_message <https://apps.usos.pwr.edu.pl/developers/api/services/mailclient/#retry_send_message>`__",":py:meth:`mail_service.retry_send_message <usos_api.services.MailService.retry_send_message>`",""
   "`send_message <https://apps.usos.pwr.edu.pl/developers/api/services/mailclient/#send_message>`__",":py:meth:`mail_service.send_message <usos_api.services.MailService.send_message>`",""
   "`update_attachment <https://apps.usos.pwr.edu.pl/developers/api/services/mailclient/#update_attachment>`__",":py:meth:`mail_service.update_attachment <usos_api.services.MailService.update_attachment>`",""
   "`update_message <https://apps.usos.pwr.edu.pl/developers/api/services/mailclient/#update_message>`__",":py:meth:`mail_service.update_message <usos_api.services.MailService.update_message>`",""
   "`update_recipients_group <https://apps.usos.pwr.edu.pl/developers/api/services/mailclient/#update_recipients_group>`__",":py:meth:`mail_service.update_recipients_group <usos_api.services.MailService.update_recipients_group>`",""
   "`user <https://apps.usos.pwr.edu.pl/developers/api/services/mailclient/#user>`__",":py:meth:`mail_service.get_user_messages <usos_api.services.MailService.get_user_messages>`",""

mailing
-------

.. csv-table::
   :header: Method, Function, Notes
   :widths: 28 54 18

   "`check_message_status <https://apps.usos.pwr.edu.pl/developers/api/services/mailing/#check_message_status>`__","","administrator"
   "`check_messages_status <https://apps.usos.pwr.edu.pl/developers/api/services/mailing/#check_messages_status>`__","","administrator"
   "`send_simple_by_template <https://apps.usos.pwr.edu.pl/developers/api/services/mailing/#send_simple_by_template>`__","","administrator"
   "`send_simple_message <https://apps.usos.pwr.edu.pl/developers/api/services/mailing/#send_simple_message>`__","","administrator"
   "`send_simple_messages <https://apps.usos.pwr.edu.pl/developers/api/services/mailing/#send_simple_messages>`__","","administrator"
   "`system_status <https://apps.usos.pwr.edu.pl/developers/api/services/mailing/#system_status>`__",":py:meth:`mail_service.get_mailing_status <usos_api.services.MailService.get_mailing_status>`",""

meetings
--------

.. csv-table::
   :header: Method, Function, Notes
   :widths: 28 54 18

   "`accept_participant <https://apps.usos.pwr.edu.pl/developers/api/services/meetings/#accept_participant>`__",":py:meth:`meeting_service.accept_participant <usos_api.services.MeetingService.accept_participant>`",""
   "`available_meetings <https://apps.usos.pwr.edu.pl/developers/api/services/meetings/#available_meetings>`__",":py:meth:`meeting_service.get_available_meetings <usos_api.services.MeetingService.get_available_meetings>`",""
   "`cart <https://apps.usos.pwr.edu.pl/developers/api/services/meetings/#cart>`__",":py:meth:`meeting_service.get_user_sign_ups <usos_api.services.MeetingService.get_user_sign_ups>`",""
   "`course_meetings <https://apps.usos.pwr.edu.pl/developers/api/services/meetings/#course_meetings>`__",":py:meth:`meeting_service.get_course_meetings <usos_api.services.MeetingService.get_course_meetings>`",""
   "`courses_with_meetings <https://apps.usos.pwr.edu.pl/developers/api/services/meetings/#courses_with_meetings>`__",":py:meth:`meeting_service.get_course_units_with_meetings <usos_api.services.MeetingService.get_course_units_with_meetings>`",""
   "`delete_note <https://apps.usos.pwr.edu.pl/developers/api/services/meetings/#delete_note>`__",":py:meth:`meeting_service.delete_note <usos_api.services.MeetingService.delete_note>`",""
   "`generate_meeting_dates <https://apps.usos.pwr.edu.pl/developers/api/services/meetings/#generate_meeting_dates>`__",":py:meth:`meeting_service.generate_dates <usos_api.services.MeetingService.generate_dates>`",""
   "`get_meeting_substantiations <https://apps.usos.pwr.edu.pl/developers/api/services/meetings/#get_meeting_substantiations>`__",":py:meth:`meeting_service.get_meeting_reasons <usos_api.services.MeetingService.get_meeting_reasons>`",""
   "`get_note <https://apps.usos.pwr.edu.pl/developers/api/services/meetings/#get_note>`__",":py:meth:`meeting_service.find_note <usos_api.services.MeetingService.find_note>`",""
   "`get_rejection_substantiations <https://apps.usos.pwr.edu.pl/developers/api/services/meetings/#get_rejection_substantiations>`__",":py:meth:`meeting_service.get_rejection_reasons <usos_api.services.MeetingService.get_rejection_reasons>`",""
   "`lecturer <https://apps.usos.pwr.edu.pl/developers/api/services/meetings/#lecturer>`__",":py:meth:`meeting_service.get_lecturer_meetings <usos_api.services.MeetingService.get_lecturer_meetings>`",""
   "`lecturer_meeting_dates <https://apps.usos.pwr.edu.pl/developers/api/services/meetings/#lecturer_meeting_dates>`__",":py:meth:`meeting_service.get_dates_of_own_meeting <usos_api.services.MeetingService.get_dates_of_own_meeting>`",""
   "`meeting <https://apps.usos.pwr.edu.pl/developers/api/services/meetings/#meeting>`__",":py:meth:`meeting_service.get_meeting <usos_api.services.MeetingService.get_meeting>`",""
   "`meeting_all_dates <https://apps.usos.pwr.edu.pl/developers/api/services/meetings/#meeting_all_dates>`__",":py:meth:`meeting_service.get_all_meeting_dates <usos_api.services.MeetingService.get_all_meeting_dates>`",""
   "`meeting_date <https://apps.usos.pwr.edu.pl/developers/api/services/meetings/#meeting_date>`__",":py:meth:`meeting_service.get_meeting_date <usos_api.services.MeetingService.get_meeting_date>`",""
   "`meeting_date_participants <https://apps.usos.pwr.edu.pl/developers/api/services/meetings/#meeting_date_participants>`__",":py:meth:`meeting_service.get_participants <usos_api.services.MeetingService.get_participants>`",""
   "`meeting_dates <https://apps.usos.pwr.edu.pl/developers/api/services/meetings/#meeting_dates>`__",":py:meth:`meeting_service.get_meeting_dates_by_ids <usos_api.services.MeetingService.get_meeting_dates_by_ids>`",""
   "`meetings <https://apps.usos.pwr.edu.pl/developers/api/services/meetings/#meetings>`__",":py:meth:`meeting_service.get_meetings <usos_api.services.MeetingService.get_meetings>`",""
   "`note <https://apps.usos.pwr.edu.pl/developers/api/services/meetings/#note>`__",":py:meth:`meeting_service.get_note <usos_api.services.MeetingService.get_note>`",""
   "`open_meeting_dates <https://apps.usos.pwr.edu.pl/developers/api/services/meetings/#open_meeting_dates>`__",":py:meth:`meeting_service.get_open_dates_of_lecturer <usos_api.services.MeetingService.get_open_dates_of_lecturer>`",""
   "`participant <https://apps.usos.pwr.edu.pl/developers/api/services/meetings/#participant>`__",":py:meth:`meeting_service.get_participant <usos_api.services.MeetingService.get_participant>`",""
   "`participants <https://apps.usos.pwr.edu.pl/developers/api/services/meetings/#participants>`__",":py:meth:`meeting_service.get_participants_by_ids <usos_api.services.MeetingService.get_participants_by_ids>`",""
   "`put_note <https://apps.usos.pwr.edu.pl/developers/api/services/meetings/#put_note>`__",":py:meth:`meeting_service.save_note <usos_api.services.MeetingService.save_note>`",""
   "`reject_participant <https://apps.usos.pwr.edu.pl/developers/api/services/meetings/#reject_participant>`__",":py:meth:`meeting_service.reject_participant <usos_api.services.MeetingService.reject_participant>`",""
   "`search_meeting_dates <https://apps.usos.pwr.edu.pl/developers/api/services/meetings/#search_meeting_dates>`__",":py:meth:`meeting_service.get_meeting_dates <usos_api.services.MeetingService.get_meeting_dates>`",""
   "`sign_off <https://apps.usos.pwr.edu.pl/developers/api/services/meetings/#sign_off>`__",":py:meth:`meeting_service.sign_off <usos_api.services.MeetingService.sign_off>`",""
   "`sign_up <https://apps.usos.pwr.edu.pl/developers/api/services/meetings/#sign_up>`__",":py:meth:`meeting_service.sign_up <usos_api.services.MeetingService.sign_up>`",""
   "`sign_up_non_usos_person <https://apps.usos.pwr.edu.pl/developers/api/services/meetings/#sign_up_non_usos_person>`__",":py:meth:`meeting_service.sign_up_external_person <usos_api.services.MeetingService.sign_up_external_person>`",""
   "`sign_up_specific_user <https://apps.usos.pwr.edu.pl/developers/api/services/meetings/#sign_up_specific_user>`__",":py:meth:`meeting_service.sign_up_user <usos_api.services.MeetingService.sign_up_user>`",""
   "`substantiation <https://apps.usos.pwr.edu.pl/developers/api/services/meetings/#substantiation>`__",":py:meth:`meeting_service.get_reason <usos_api.services.MeetingService.get_reason>`",""
   "`user_calendar <https://apps.usos.pwr.edu.pl/developers/api/services/meetings/#user_calendar>`__",":py:meth:`meeting_service.get_dates_of_lecturer <usos_api.services.MeetingService.get_dates_of_lecturer>`",""

mobility
--------

.. csv-table::
   :header: Method, Function, Notes
   :widths: 28 54 18

   "`approval <https://apps.usos.pwr.edu.pl/developers/api/services/mobility/#approval>`__",":py:meth:`mobility_service.get_approval <usos_api.services.MobilityService.get_approval>`",""
   "`approve <https://apps.usos.pwr.edu.pl/developers/api/services/mobility/#approve>`__",":py:meth:`mobility_service.approve_version <usos_api.services.MobilityService.approve_version>`",""
   "`cancel_approvals <https://apps.usos.pwr.edu.pl/developers/api/services/mobility/#cancel_approvals>`__",":py:meth:`mobility_service.cancel_approvals <usos_api.services.MobilityService.cancel_approvals>`",""
   "`cancel_version <https://apps.usos.pwr.edu.pl/developers/api/services/mobility/#cancel_version>`__",":py:meth:`mobility_service.cancel_version <usos_api.services.MobilityService.cancel_version>`",""
   "`change_reason <https://apps.usos.pwr.edu.pl/developers/api/services/mobility/#change_reason>`__",":py:meth:`mobility_service.get_change_reason <usos_api.services.MobilityService.get_change_reason>`",""
   "`change_reasons <https://apps.usos.pwr.edu.pl/developers/api/services/mobility/#change_reasons>`__",":py:meth:`mobility_service.get_change_reasons <usos_api.services.MobilityService.get_change_reasons>`",""
   "`component <https://apps.usos.pwr.edu.pl/developers/api/services/mobility/#component>`__",":py:meth:`mobility_service.get_component <usos_api.services.MobilityService.get_component>`",""
   "`coordinator <https://apps.usos.pwr.edu.pl/developers/api/services/mobility/#coordinator>`__",":py:meth:`mobility_service.get_coordinator_mobilities <usos_api.services.MobilityService.get_coordinator_mobilities>`",""
   "`create_cnr <https://apps.usos.pwr.edu.pl/developers/api/services/mobility/#create_cnr>`__",":py:meth:`mobility_service.send_change_notification <usos_api.services.MobilityService.send_change_notification>`",""
   "`create_component <https://apps.usos.pwr.edu.pl/developers/api/services/mobility/#create_component>`__",":py:meth:`mobility_service.create_component <usos_api.services.MobilityService.create_component>`",""
   "`create_draft <https://apps.usos.pwr.edu.pl/developers/api/services/mobility/#create_draft>`__",":py:meth:`mobility_service.create_version <usos_api.services.MobilityService.create_version>`",""
   "`create_external_user <https://apps.usos.pwr.edu.pl/developers/api/services/mobility/#create_external_user>`__",":py:meth:`mobility_service.create_external_user <usos_api.services.MobilityService.create_external_user>`",""
   "`create_la <https://apps.usos.pwr.edu.pl/developers/api/services/mobility/#create_la>`__",":py:meth:`mobility_service.create_learning_agreement <usos_api.services.MobilityService.create_learning_agreement>`",""
   "`decision <https://apps.usos.pwr.edu.pl/developers/api/services/mobility/#decision>`__",":py:meth:`mobility_service.get_decision <usos_api.services.MobilityService.get_decision>`",""
   "`decision_points <https://apps.usos.pwr.edu.pl/developers/api/services/mobility/#decision_points>`__",":py:meth:`mobility_service.get_decision_points <usos_api.services.MobilityService.get_decision_points>`",""
   "`decisions_course <https://apps.usos.pwr.edu.pl/developers/api/services/mobility/#decisions_course>`__",":py:meth:`mobility_service.get_decision_course <usos_api.services.MobilityService.get_decision_course>`",""
   "`delete_component <https://apps.usos.pwr.edu.pl/developers/api/services/mobility/#delete_component>`__",":py:meth:`mobility_service.delete_component <usos_api.services.MobilityService.delete_component>`",""
   "`delete_decisions_course <https://apps.usos.pwr.edu.pl/developers/api/services/mobility/#delete_decisions_course>`__",":py:meth:`mobility_service.delete_decision_course <usos_api.services.MobilityService.delete_decision_course>`",""
   "`delete_decisions_points <https://apps.usos.pwr.edu.pl/developers/api/services/mobility/#delete_decisions_points>`__",":py:meth:`mobility_service.delete_decision_points <usos_api.services.MobilityService.delete_decision_points>`",""
   "`delete_external_course <https://apps.usos.pwr.edu.pl/developers/api/services/mobility/#delete_external_course>`__",":py:meth:`mobility_service.delete_external_course <usos_api.services.MobilityService.delete_external_course>`",""
   "`delete_external_unit <https://apps.usos.pwr.edu.pl/developers/api/services/mobility/#delete_external_unit>`__",":py:meth:`mobility_service.delete_external_course_unit <usos_api.services.MobilityService.delete_external_course_unit>`","44 / 45"
   "`delete_la <https://apps.usos.pwr.edu.pl/developers/api/services/mobility/#delete_la>`__",":py:meth:`mobility_service.delete_learning_agreement <usos_api.services.MobilityService.delete_learning_agreement>`",""
   "`delete_version <https://apps.usos.pwr.edu.pl/developers/api/services/mobility/#delete_version>`__",":py:meth:`mobility_service.delete_version <usos_api.services.MobilityService.delete_version>`",""
   "`external_course <https://apps.usos.pwr.edu.pl/developers/api/services/mobility/#external_course>`__",":py:meth:`mobility_service.get_external_course <usos_api.services.MobilityService.get_external_course>`",""
   "`external_course_unit <https://apps.usos.pwr.edu.pl/developers/api/services/mobility/#external_course_unit>`__",":py:meth:`mobility_service.get_external_course_unit <usos_api.services.MobilityService.get_external_course_unit>`","44 / 45"
   "`external_user <https://apps.usos.pwr.edu.pl/developers/api/services/mobility/#external_user>`__",":py:meth:`mobility_service.get_external_user <usos_api.services.MobilityService.get_external_user>`",""
   "`fetch_pdf <https://apps.usos.pwr.edu.pl/developers/api/services/mobility/#fetch_pdf>`__",":py:meth:`mobility_service.get_agreement_pdf <usos_api.services.MobilityService.get_agreement_pdf>`","beta, 40 / 45"
   "`institution <https://apps.usos.pwr.edu.pl/developers/api/services/mobility/#institution>`__",":py:meth:`mobility_service.get_institution <usos_api.services.MobilityService.get_institution>`",""
   "`la <https://apps.usos.pwr.edu.pl/developers/api/services/mobility/#la>`__",":py:meth:`mobility_service.get_learning_agreement <usos_api.services.MobilityService.get_learning_agreement>`",""
   "`la_to_decision <https://apps.usos.pwr.edu.pl/developers/api/services/mobility/#la_to_decision>`__",":py:meth:`mobility_service.link_decision <usos_api.services.MobilityService.link_decision>`",""
   "`la_version <https://apps.usos.pwr.edu.pl/developers/api/services/mobility/#la_version>`__",":py:meth:`mobility_service.get_version <usos_api.services.MobilityService.get_version>`",""
   "`language <https://apps.usos.pwr.edu.pl/developers/api/services/mobility/#language>`__",":py:meth:`mobility_service.get_language <usos_api.services.MobilityService.get_language>`","44 / 45"
   "`languages_index <https://apps.usos.pwr.edu.pl/developers/api/services/mobility/#languages_index>`__",":py:meth:`mobility_service.get_languages_index <usos_api.services.MobilityService.get_languages_index>`","44 / 45"
   "`mobility <https://apps.usos.pwr.edu.pl/developers/api/services/mobility/#mobility>`__",":py:meth:`mobility_service.get_mobility <usos_api.services.MobilityService.get_mobility>`",""
   "`points_type <https://apps.usos.pwr.edu.pl/developers/api/services/mobility/#points_type>`__",":py:meth:`mobility_service.get_points_type <usos_api.services.MobilityService.get_points_type>`",""
   "`points_type_index <https://apps.usos.pwr.edu.pl/developers/api/services/mobility/#points_type_index>`__",":py:meth:`mobility_service.get_points_types_index <usos_api.services.MobilityService.get_points_types_index>`",""
   "`search_course <https://apps.usos.pwr.edu.pl/developers/api/services/mobility/#search_course>`__",":py:meth:`mobility_service.search_courses <usos_api.services.MobilityService.search_courses>`",""
   "`student <https://apps.usos.pwr.edu.pl/developers/api/services/mobility/#student>`__",":py:meth:`mobility_service.get_student_mobilities <usos_api.services.MobilityService.get_student_mobilities>`",""
   "`update_component <https://apps.usos.pwr.edu.pl/developers/api/services/mobility/#update_component>`__",":py:meth:`mobility_service.update_component <usos_api.services.MobilityService.update_component>`",""
   "`update_decision <https://apps.usos.pwr.edu.pl/developers/api/services/mobility/#update_decision>`__",":py:meth:`mobility_service.update_decision <usos_api.services.MobilityService.update_decision>`",""
   "`update_decision_course <https://apps.usos.pwr.edu.pl/developers/api/services/mobility/#update_decision_course>`__",":py:meth:`mobility_service.update_decision_course <usos_api.services.MobilityService.update_decision_course>`",""
   "`update_decision_points <https://apps.usos.pwr.edu.pl/developers/api/services/mobility/#update_decision_points>`__",":py:meth:`mobility_service.update_decision_points <usos_api.services.MobilityService.update_decision_points>`",""
   "`update_external_course <https://apps.usos.pwr.edu.pl/developers/api/services/mobility/#update_external_course>`__",":py:meth:`mobility_service.update_external_course <usos_api.services.MobilityService.update_external_course>`",""
   "`update_external_unit <https://apps.usos.pwr.edu.pl/developers/api/services/mobility/#update_external_unit>`__",":py:meth:`mobility_service.update_external_course_unit <usos_api.services.MobilityService.update_external_course_unit>`","44 / 45"
   "`update_external_user <https://apps.usos.pwr.edu.pl/developers/api/services/mobility/#update_external_user>`__",":py:meth:`mobility_service.update_external_user <usos_api.services.MobilityService.update_external_user>`",""
   "`update_la <https://apps.usos.pwr.edu.pl/developers/api/services/mobility/#update_la>`__",":py:meth:`mobility_service.update_learning_agreement <usos_api.services.MobilityService.update_learning_agreement>`",""
   "`update_la_status <https://apps.usos.pwr.edu.pl/developers/api/services/mobility/#update_la_status>`__",":py:meth:`mobility_service.update_learning_agreement_status <usos_api.services.MobilityService.update_learning_agreement_status>`",""
   "`update_mobility <https://apps.usos.pwr.edu.pl/developers/api/services/mobility/#update_mobility>`__",":py:meth:`mobility_service.update_mobility <usos_api.services.MobilityService.update_mobility>`",""
   "`update_status <https://apps.usos.pwr.edu.pl/developers/api/services/mobility/#update_status>`__","","administrator"

news
----

.. csv-table::
   :header: Method, Function, Notes
   :widths: 28 54 18

   "`article <https://apps.usos.pwr.edu.pl/developers/api/services/news/#article>`__",":py:meth:`news_service.get_article <usos_api.services.NewsService.get_article>`","beta"
   "`articles <https://apps.usos.pwr.edu.pl/developers/api/services/news/#articles>`__",":py:meth:`news_service.get_articles <usos_api.services.NewsService.get_articles>`","beta"
   "`category_index <https://apps.usos.pwr.edu.pl/developers/api/services/news/#category_index>`__",":py:meth:`news_service.get_categories_index <usos_api.services.NewsService.get_categories_index>`","beta"
   "`search <https://apps.usos.pwr.edu.pl/developers/api/services/news/#search>`__",":py:meth:`news_service.search_articles <usos_api.services.NewsService.search_articles>`","beta"

oauth
-----

.. csv-table::
   :header: Method, Function, Notes
   :widths: 28 54 18

   "`access_token <https://apps.usos.pwr.edu.pl/developers/api/services/oauth/#access_token>`__","``authorize``",""
   "`authorize <https://apps.usos.pwr.edu.pl/developers/api/services/oauth/#authorize>`__","``get_authorization_url``",""
   "`proxy <https://apps.usos.pwr.edu.pl/developers/api/services/oauth/#proxy>`__","",""
   "`request_token <https://apps.usos.pwr.edu.pl/developers/api/services/oauth/#request_token>`__","``get_authorization_url``",""
   "`revoke_consumer_key <https://apps.usos.pwr.edu.pl/developers/api/services/oauth/#revoke_consumer_key>`__","",""
   "`revoke_token <https://apps.usos.pwr.edu.pl/developers/api/services/oauth/#revoke_token>`__","``connection.auth_manager.logout``",""

oauth2
------

.. csv-table::
   :header: Method, Function, Notes
   :widths: 28 54 18

   "`impersonated_token <https://apps.usos.pwr.edu.pl/developers/api/services/oauth2/#impersonated_token>`__","","administrator, beta"

payments
--------

.. csv-table::
   :header: Method, Function, Notes
   :widths: 28 54 18

   "`choose_installment_plan <https://apps.usos.pwr.edu.pl/developers/api/services/payments/#choose_installment_plan>`__",":py:meth:`payment_service.choose_installment_plan <usos_api.services.PaymentService.choose_installment_plan>`",""
   "`installment <https://apps.usos.pwr.edu.pl/developers/api/services/payments/#installment>`__",":py:meth:`payment_service.get_installment <usos_api.services.PaymentService.get_installment>`",""
   "`installment_plan <https://apps.usos.pwr.edu.pl/developers/api/services/payments/#installment_plan>`__",":py:meth:`payment_service.get_installment_plan <usos_api.services.PaymentService.get_installment_plan>`",""
   "`payment <https://apps.usos.pwr.edu.pl/developers/api/services/payments/#payment>`__",":py:meth:`payment_service.get_payment <usos_api.services.PaymentService.get_payment>`",""
   "`remittance <https://apps.usos.pwr.edu.pl/developers/api/services/payments/#remittance>`__",":py:meth:`payment_service.get_remittance <usos_api.services.PaymentService.get_remittance>`",""
   "`user_accounts <https://apps.usos.pwr.edu.pl/developers/api/services/payments/#user_accounts>`__",":py:meth:`payment_service.get_user_accounts <usos_api.services.PaymentService.get_user_accounts>`",""
   "`user_payments <https://apps.usos.pwr.edu.pl/developers/api/services/payments/#user_payments>`__",":py:meth:`payment_service.get_user_payments <usos_api.services.PaymentService.get_user_payments>`",""
   "`user_remittances <https://apps.usos.pwr.edu.pl/developers/api/services/payments/#user_remittances>`__",":py:meth:`payment_service.get_user_remittances <usos_api.services.PaymentService.get_user_remittances>`",""

phones
------

.. csv-table::
   :header: Method, Function, Notes
   :widths: 28 54 18

   "`phone_number <https://apps.usos.pwr.edu.pl/developers/api/services/phones/#phone_number>`__",":py:meth:`building_service.get_phone_number <usos_api.services.BuildingService.get_phone_number>`","beta"
   "`phone_type <https://apps.usos.pwr.edu.pl/developers/api/services/phones/#phone_type>`__",":py:meth:`building_service.get_phone_type <usos_api.services.BuildingService.get_phone_type>`","beta"
   "`replace <https://apps.usos.pwr.edu.pl/developers/api/services/phones/#replace>`__","","administrator, beta"
   "`select <https://apps.usos.pwr.edu.pl/developers/api/services/phones/#select>`__","","administrator, beta"

photos
------

.. csv-table::
   :header: Method, Function, Notes
   :widths: 28 54 18

   "`can_see_photo <https://apps.usos.pwr.edu.pl/developers/api/services/photos/#can_see_photo>`__",":py:meth:`user_service.can_see_photo <usos_api.services.UserService.can_see_photo>`","beta"
   "`delete_photo <https://apps.usos.pwr.edu.pl/developers/api/services/photos/#delete_photo>`__","","administrator, beta"
   "`my_photo_visibility <https://apps.usos.pwr.edu.pl/developers/api/services/photos/#my_photo_visibility>`__",":py:meth:`user_service.get_photo_visibility <usos_api.services.UserService.get_photo_visibility>`",""
   "`photo <https://apps.usos.pwr.edu.pl/developers/api/services/photos/#photo>`__",":py:meth:`user_service.get_photo <usos_api.services.UserService.get_photo>`","beta"
   "`settings <https://apps.usos.pwr.edu.pl/developers/api/services/photos/#settings>`__","","administrator, beta"
   "`update_photo <https://apps.usos.pwr.edu.pl/developers/api/services/photos/#update_photo>`__","","administrator, beta"

pit
---

.. csv-table::
   :header: Method, Function, Notes
   :widths: 28 54 18

   "`fetch_pdf <https://apps.usos.pwr.edu.pl/developers/api/services/pit/#fetch_pdf>`__","","administrator, beta"
   "`pit <https://apps.usos.pwr.edu.pl/developers/api/services/pit/#pit>`__","","administrator, beta"
   "`user <https://apps.usos.pwr.edu.pl/developers/api/services/pit/#user>`__","","administrator, beta"

plctests
--------

.. csv-table::
   :header: Method, Function, Notes
   :widths: 28 54 18

   "`test <https://apps.usos.pwr.edu.pl/developers/api/services/plctests/#test>`__",":py:meth:`placement_test_service.get_test <usos_api.services.PlacementTestService.get_test>`","beta"
   "`test_result <https://apps.usos.pwr.edu.pl/developers/api/services/plctests/#test_result>`__",":py:meth:`placement_test_service.get_result <usos_api.services.PlacementTestService.get_result>`","beta"
   "`tests_index <https://apps.usos.pwr.edu.pl/developers/api/services/plctests/#tests_index>`__",":py:meth:`placement_test_service.get_test_ids <usos_api.services.PlacementTestService.get_test_ids>`","beta"
   "`update_result <https://apps.usos.pwr.edu.pl/developers/api/services/plctests/#update_result>`__","","administrator, beta"
   "`update_results <https://apps.usos.pwr.edu.pl/developers/api/services/plctests/#update_results>`__","","administrator, beta"
   "`user <https://apps.usos.pwr.edu.pl/developers/api/services/plctests/#user>`__",":py:meth:`placement_test_service.get_results <usos_api.services.PlacementTestService.get_results>`","beta"

prgroups
--------

.. csv-table::
   :header: Method, Function, Notes
   :widths: 28 54 18

   "`admin <https://apps.usos.pwr.edu.pl/developers/api/services/prgroups/#admin>`__",":py:meth:`user_group_service.get_administered_primary_groups <usos_api.services.UserGroupService.get_administered_primary_groups>`","beta"
   "`auto_assign_users <https://apps.usos.pwr.edu.pl/developers/api/services/prgroups/#auto_assign_users>`__","","administrator, beta"
   "`create_descriptor <https://apps.usos.pwr.edu.pl/developers/api/services/prgroups/#create_descriptor>`__","","administrator, beta"
   "`delete_descriptors <https://apps.usos.pwr.edu.pl/developers/api/services/prgroups/#delete_descriptors>`__","","administrator, beta"
   "`descriptor <https://apps.usos.pwr.edu.pl/developers/api/services/prgroups/#descriptor>`__","","administrator, beta"
   "`descriptors <https://apps.usos.pwr.edu.pl/developers/api/services/prgroups/#descriptors>`__","","administrator, beta"
   "`descriptors_all <https://apps.usos.pwr.edu.pl/developers/api/services/prgroups/#descriptors_all>`__","","administrator, beta"
   "`primary_group <https://apps.usos.pwr.edu.pl/developers/api/services/prgroups/#primary_group>`__",":py:meth:`user_group_service.get_primary_group <usos_api.services.UserGroupService.get_primary_group>`","beta"
   "`primary_groups <https://apps.usos.pwr.edu.pl/developers/api/services/prgroups/#primary_groups>`__",":py:meth:`user_group_service.get_primary_groups <usos_api.services.UserGroupService.get_primary_groups>`","beta"
   "`schema <https://apps.usos.pwr.edu.pl/developers/api/services/prgroups/#schema>`__","","administrator, beta"
   "`update_descriptor <https://apps.usos.pwr.edu.pl/developers/api/services/prgroups/#update_descriptor>`__","","administrator, beta"
   "`update_user <https://apps.usos.pwr.edu.pl/developers/api/services/prgroups/#update_user>`__","","administrator, beta"
   "`user <https://apps.usos.pwr.edu.pl/developers/api/services/prgroups/#user>`__",":py:meth:`user_group_service.get_primary_groups_of_user <usos_api.services.UserGroupService.get_primary_groups_of_user>`","beta"

progs
-----

.. csv-table::
   :header: Method, Function, Notes
   :widths: 28 54 18

   "`programme <https://apps.usos.pwr.edu.pl/developers/api/services/progs/#programme>`__",":py:meth:`programme_service.get_programme <usos_api.services.ProgrammeService.get_programme>`",""
   "`programmes <https://apps.usos.pwr.edu.pl/developers/api/services/progs/#programmes>`__",":py:meth:`programme_service.get_programmes <usos_api.services.ProgrammeService.get_programmes>`",""
   "`search <https://apps.usos.pwr.edu.pl/developers/api/services/progs/#search>`__",":py:meth:`programme_service.search_programmes <usos_api.services.ProgrammeService.search_programmes>`",""
   "`search_history_affect <https://apps.usos.pwr.edu.pl/developers/api/services/progs/#search_history_affect>`__",":py:meth:`programme_service.add_to_search_history <usos_api.services.ProgrammeService.add_to_search_history>`",""
   "`stage <https://apps.usos.pwr.edu.pl/developers/api/services/progs/#stage>`__",":py:meth:`programme_service.get_stage <usos_api.services.ProgrammeService.get_stage>`",""
   "`student <https://apps.usos.pwr.edu.pl/developers/api/services/progs/#student>`__",":py:meth:`programme_service.get_student_programmes <usos_api.services.ProgrammeService.get_student_programmes>`",""
   "`student_programme <https://apps.usos.pwr.edu.pl/developers/api/services/progs/#student_programme>`__",":py:meth:`programme_service.get_student_programme <usos_api.services.ProgrammeService.get_student_programme>`",""
   "`student_programmes <https://apps.usos.pwr.edu.pl/developers/api/services/progs/#student_programmes>`__",":py:meth:`programme_service.get_student_programmes_by_ids <usos_api.services.ProgrammeService.get_student_programmes_by_ids>`",""

pwr_diploma
-----------

.. csv-table::
   :header: Method, Function, Notes
   :widths: 28 54 18

   "`student_data_test <https://apps.usos.pwr.edu.pl/developers/api/services/pwr_diploma/#student_data_test>`__","","administrator, 1 / 45"

registrations
-------------

.. csv-table::
   :header: Method, Function, Notes
   :widths: 28 54 18

   "`course_registration_rounds <https://apps.usos.pwr.edu.pl/developers/api/services/registrations/#course_registration_rounds>`__",":py:meth:`registration_service.get_registration_rounds <usos_api.services.RegistrationService.get_registration_rounds>`",""
   "`courses_cart <https://apps.usos.pwr.edu.pl/developers/api/services/registrations/#courses_cart>`__",":py:meth:`registration_service.get_courses_cart <usos_api.services.RegistrationService.get_courses_cart>`",""
   "`faculty_registrations <https://apps.usos.pwr.edu.pl/developers/api/services/registrations/#faculty_registrations>`__",":py:meth:`registration_service.get_faculty_registrations <usos_api.services.RegistrationService.get_faculty_registrations>`",""
   "`faculty_token_registrations <https://apps.usos.pwr.edu.pl/developers/api/services/registrations/#faculty_token_registrations>`__",":py:meth:`registration_service.get_faculty_token_registrations <usos_api.services.RegistrationService.get_faculty_token_registrations>`",""
   "`ranking <https://apps.usos.pwr.edu.pl/developers/api/services/registrations/#ranking>`__",":py:meth:`registration_service.get_ranking <usos_api.services.RegistrationService.get_ranking>`",""
   "`register <https://apps.usos.pwr.edu.pl/developers/api/services/registrations/#register>`__",":py:meth:`registration_service.register_to_course <usos_api.services.RegistrationService.register_to_course>`",""
   "`registration <https://apps.usos.pwr.edu.pl/developers/api/services/registrations/#registration>`__",":py:meth:`registration_service.get_registration <usos_api.services.RegistrationService.get_registration>`",""
   "`registration_course <https://apps.usos.pwr.edu.pl/developers/api/services/registrations/#registration_course>`__",":py:meth:`registration_service.get_registration_course <usos_api.services.RegistrationService.get_registration_course>`",""
   "`registration_round <https://apps.usos.pwr.edu.pl/developers/api/services/registrations/#registration_round>`__",":py:meth:`registration_service.get_registration_round <usos_api.services.RegistrationService.get_registration_round>`",""
   "`registration_round_courses <https://apps.usos.pwr.edu.pl/developers/api/services/registrations/#registration_round_courses>`__",":py:meth:`registration_service.get_round_courses <usos_api.services.RegistrationService.get_round_courses>`",""
   "`search_rounds <https://apps.usos.pwr.edu.pl/developers/api/services/registrations/#search_rounds>`__",":py:meth:`registration_service.search_rounds <usos_api.services.RegistrationService.search_rounds>`",""
   "`search_token_rounds <https://apps.usos.pwr.edu.pl/developers/api/services/registrations/#search_token_rounds>`__",":py:meth:`registration_service.search_token_rounds <usos_api.services.RegistrationService.search_token_rounds>`",""
   "`token_registration <https://apps.usos.pwr.edu.pl/developers/api/services/registrations/#token_registration>`__",":py:meth:`registration_service.get_token_registration <usos_api.services.RegistrationService.get_token_registration>`",""
   "`token_registration_course <https://apps.usos.pwr.edu.pl/developers/api/services/registrations/#token_registration_course>`__",":py:meth:`registration_service.get_token_registration_course <usos_api.services.RegistrationService.get_token_registration_course>`",""
   "`token_registration_round <https://apps.usos.pwr.edu.pl/developers/api/services/registrations/#token_registration_round>`__",":py:meth:`registration_service.get_token_registration_round <usos_api.services.RegistrationService.get_token_registration_round>`",""
   "`unregister <https://apps.usos.pwr.edu.pl/developers/api/services/registrations/#unregister>`__",":py:meth:`registration_service.unregister_from_course <usos_api.services.RegistrationService.unregister_from_course>`",""
   "`user_registrations <https://apps.usos.pwr.edu.pl/developers/api/services/registrations/#user_registrations>`__",":py:meth:`registration_service.get_user_registrations <usos_api.services.RegistrationService.get_user_registrations>`",""
   "`user_token_registrations <https://apps.usos.pwr.edu.pl/developers/api/services/registrations/#user_token_registrations>`__",":py:meth:`registration_service.get_user_token_registrations <usos_api.services.RegistrationService.get_user_token_registrations>`",""

slips
-----

.. csv-table::
   :header: Method, Function, Notes
   :widths: 28 54 18

   "`add_question <https://apps.usos.pwr.edu.pl/developers/api/services/slips/#add_question>`__",":py:meth:`slip_service.add_question <usos_api.services.SlipService.add_question>`","beta"
   "`create_template <https://apps.usos.pwr.edu.pl/developers/api/services/slips/#create_template>`__",":py:meth:`slip_service.create_template <usos_api.services.SlipService.create_template>`","beta"
   "`delete_question <https://apps.usos.pwr.edu.pl/developers/api/services/slips/#delete_question>`__",":py:meth:`slip_service.delete_question <usos_api.services.SlipService.delete_question>`","beta"
   "`delete_slip <https://apps.usos.pwr.edu.pl/developers/api/services/slips/#delete_slip>`__",":py:meth:`slip_service.delete_slip <usos_api.services.SlipService.delete_slip>`","beta"
   "`delete_template <https://apps.usos.pwr.edu.pl/developers/api/services/slips/#delete_template>`__",":py:meth:`slip_service.delete_template <usos_api.services.SlipService.delete_template>`","beta"
   "`issue_slip <https://apps.usos.pwr.edu.pl/developers/api/services/slips/#issue_slip>`__",":py:meth:`slip_service.issue_slip <usos_api.services.SlipService.issue_slip>`","beta"
   "`question <https://apps.usos.pwr.edu.pl/developers/api/services/slips/#question>`__",":py:meth:`slip_service.get_question <usos_api.services.SlipService.get_question>`","beta"
   "`questions <https://apps.usos.pwr.edu.pl/developers/api/services/slips/#questions>`__",":py:meth:`slip_service.get_questions <usos_api.services.SlipService.get_questions>`","beta"
   "`search_answerer <https://apps.usos.pwr.edu.pl/developers/api/services/slips/#search_answerer>`__",":py:meth:`slip_service.search_answerers <usos_api.services.SlipService.search_answerers>`","beta"
   "`search_issuer <https://apps.usos.pwr.edu.pl/developers/api/services/slips/#search_issuer>`__",":py:meth:`slip_service.search_issuers <usos_api.services.SlipService.search_issuers>`","beta"
   "`search_slips <https://apps.usos.pwr.edu.pl/developers/api/services/slips/#search_slips>`__",":py:meth:`slip_service.search_slips <usos_api.services.SlipService.search_slips>`","beta"
   "`search_templates <https://apps.usos.pwr.edu.pl/developers/api/services/slips/#search_templates>`__",":py:meth:`slip_service.search_templates <usos_api.services.SlipService.search_templates>`","beta"
   "`slip <https://apps.usos.pwr.edu.pl/developers/api/services/slips/#slip>`__",":py:meth:`slip_service.get_slip <usos_api.services.SlipService.get_slip>`","beta"
   "`slipquestion <https://apps.usos.pwr.edu.pl/developers/api/services/slips/#slipquestion>`__",":py:meth:`slip_service.get_slip_item <usos_api.services.SlipService.get_slip_item>`","beta"
   "`slipquestions <https://apps.usos.pwr.edu.pl/developers/api/services/slips/#slipquestions>`__",":py:meth:`slip_service.get_slip_items <usos_api.services.SlipService.get_slip_items>`","beta"
   "`slips <https://apps.usos.pwr.edu.pl/developers/api/services/slips/#slips>`__",":py:meth:`slip_service.get_slips <usos_api.services.SlipService.get_slips>`","beta"
   "`template <https://apps.usos.pwr.edu.pl/developers/api/services/slips/#template>`__",":py:meth:`slip_service.get_template <usos_api.services.SlipService.get_template>`","beta"
   "`templates <https://apps.usos.pwr.edu.pl/developers/api/services/slips/#templates>`__",":py:meth:`slip_service.get_templates <usos_api.services.SlipService.get_templates>`","beta"
   "`to_be_answered <https://apps.usos.pwr.edu.pl/developers/api/services/slips/#to_be_answered>`__",":py:meth:`slip_service.get_items_to_answer <usos_api.services.SlipService.get_items_to_answer>`","beta"
   "`trigger <https://apps.usos.pwr.edu.pl/developers/api/services/slips/#trigger>`__",":py:meth:`slip_service.get_trigger <usos_api.services.SlipService.get_trigger>`","beta"
   "`trigger_index <https://apps.usos.pwr.edu.pl/developers/api/services/slips/#trigger_index>`__",":py:meth:`slip_service.get_triggers_index <usos_api.services.SlipService.get_triggers_index>`","beta"
   "`triggers <https://apps.usos.pwr.edu.pl/developers/api/services/slips/#triggers>`__",":py:meth:`slip_service.get_triggers <usos_api.services.SlipService.get_triggers>`","beta"
   "`update_question <https://apps.usos.pwr.edu.pl/developers/api/services/slips/#update_question>`__",":py:meth:`slip_service.update_question <usos_api.services.SlipService.update_question>`","beta"
   "`update_slip <https://apps.usos.pwr.edu.pl/developers/api/services/slips/#update_slip>`__",":py:meth:`slip_service.update_slip <usos_api.services.SlipService.update_slip>`","beta"
   "`update_slipquestion <https://apps.usos.pwr.edu.pl/developers/api/services/slips/#update_slipquestion>`__",":py:meth:`slip_service.update_slip_item <usos_api.services.SlipService.update_slip_item>`","beta"
   "`update_template <https://apps.usos.pwr.edu.pl/developers/api/services/slips/#update_template>`__",":py:meth:`slip_service.update_template <usos_api.services.SlipService.update_template>`","beta"
   "`user_roles <https://apps.usos.pwr.edu.pl/developers/api/services/slips/#user_roles>`__",":py:meth:`slip_service.get_user_roles <usos_api.services.SlipService.get_user_roles>`","beta"

statements
----------

.. csv-table::
   :header: Method, Function, Notes
   :widths: 28 54 18

   "`awaiting_statements <https://apps.usos.pwr.edu.pl/developers/api/services/statements/#awaiting_statements>`__","","administrator"
   "`statement <https://apps.usos.pwr.edu.pl/developers/api/services/statements/#statement>`__","","administrator"
   "`statement_declaration <https://apps.usos.pwr.edu.pl/developers/api/services/statements/#statement_declaration>`__","","administrator"
   "`statement_declarations <https://apps.usos.pwr.edu.pl/developers/api/services/statements/#statement_declarations>`__","","administrator"
   "`statements <https://apps.usos.pwr.edu.pl/developers/api/services/statements/#statements>`__","","administrator"
   "`user_statements <https://apps.usos.pwr.edu.pl/developers/api/services/statements/#user_statements>`__","","administrator"
   "`user_status <https://apps.usos.pwr.edu.pl/developers/api/services/statements/#user_status>`__","","administrator"

surveys
-------

.. csv-table::
   :header: Method, Function, Notes
   :widths: 28 54 18

   "`fill_out <https://apps.usos.pwr.edu.pl/developers/api/services/surveys/#fill_out>`__","","deprecated"
   "`fill_out2 <https://apps.usos.pwr.edu.pl/developers/api/services/surveys/#fill_out2>`__",":py:meth:`survey_service.fill_out_survey <usos_api.services.SurveyService.fill_out_survey>`","beta"
   "`survey <https://apps.usos.pwr.edu.pl/developers/api/services/surveys/#survey>`__","","deprecated"
   "`survey2 <https://apps.usos.pwr.edu.pl/developers/api/services/surveys/#survey2>`__",":py:meth:`survey_service.get_survey <usos_api.services.SurveyService.get_survey>`","beta"
   "`surveys <https://apps.usos.pwr.edu.pl/developers/api/services/surveys/#surveys>`__","","deprecated"
   "`surveys2 <https://apps.usos.pwr.edu.pl/developers/api/services/surveys/#surveys2>`__",":py:meth:`survey_service.get_surveys <usos_api.services.SurveyService.get_surveys>`","beta"
   "`surveys_about_me <https://apps.usos.pwr.edu.pl/developers/api/services/surveys/#surveys_about_me>`__","","deprecated"
   "`surveys_about_me2 <https://apps.usos.pwr.edu.pl/developers/api/services/surveys/#surveys_about_me2>`__",":py:meth:`survey_service.get_surveys_about_me <usos_api.services.SurveyService.get_surveys_about_me>`","beta"
   "`surveys_to_fill <https://apps.usos.pwr.edu.pl/developers/api/services/surveys/#surveys_to_fill>`__","","deprecated"
   "`surveys_to_fill2 <https://apps.usos.pwr.edu.pl/developers/api/services/surveys/#surveys_to_fill2>`__",":py:meth:`survey_service.get_surveys_to_fill <usos_api.services.SurveyService.get_surveys_to_fill>`","beta"

terms
-----

.. csv-table::
   :header: Method, Function, Notes
   :widths: 28 54 18

   "`search <https://apps.usos.pwr.edu.pl/developers/api/services/terms/#search>`__",":py:meth:`term_service.search_terms <usos_api.services.TermService.search_terms>`","beta"
   "`term <https://apps.usos.pwr.edu.pl/developers/api/services/terms/#term>`__",":py:meth:`term_service.get_term <usos_api.services.TermService.get_term>`",""
   "`terms <https://apps.usos.pwr.edu.pl/developers/api/services/terms/#terms>`__",":py:meth:`term_service.get_terms <usos_api.services.TermService.get_terms>`",""
   "`terms_index <https://apps.usos.pwr.edu.pl/developers/api/services/terms/#terms_index>`__",":py:meth:`term_service.get_terms_index <usos_api.services.TermService.get_terms_index>`",""

theses
------

.. csv-table::
   :header: Method, Function, Notes
   :widths: 28 54 18

   "`authorship_preference <https://apps.usos.pwr.edu.pl/developers/api/services/theses/#authorship_preference>`__","","administrator"
   "`exam_report <https://apps.usos.pwr.edu.pl/developers/api/services/theses/#exam_report>`__",":py:meth:`thesis_service.get_exam_report <usos_api.services.ThesisService.get_exam_report>`","beta"
   "`exam_reports <https://apps.usos.pwr.edu.pl/developers/api/services/theses/#exam_reports>`__",":py:meth:`thesis_service.get_exam_reports <usos_api.services.ThesisService.get_exam_reports>`","beta"
   "`search <https://apps.usos.pwr.edu.pl/developers/api/services/theses/#search>`__",":py:meth:`thesis_service.search_theses <usos_api.services.ThesisService.search_theses>`",""
   "`search_history_affect <https://apps.usos.pwr.edu.pl/developers/api/services/theses/#search_history_affect>`__",":py:meth:`thesis_service.add_to_search_history <usos_api.services.ThesisService.add_to_search_history>`",""
   "`sign_report <https://apps.usos.pwr.edu.pl/developers/api/services/theses/#sign_report>`__",":py:meth:`thesis_service.sign_exam_report <usos_api.services.ThesisService.sign_exam_report>`","beta"
   "`signable_reports <https://apps.usos.pwr.edu.pl/developers/api/services/theses/#signable_reports>`__",":py:meth:`thesis_service.get_signable_exam_reports <usos_api.services.ThesisService.get_signable_exam_reports>`","beta"
   "`theses <https://apps.usos.pwr.edu.pl/developers/api/services/theses/#theses>`__",":py:meth:`thesis_service.get_theses <usos_api.services.ThesisService.get_theses>`",""
   "`thesis <https://apps.usos.pwr.edu.pl/developers/api/services/theses/#thesis>`__",":py:meth:`thesis_service.get_thesis <usos_api.services.ThesisService.get_thesis>`",""
   "`user <https://apps.usos.pwr.edu.pl/developers/api/services/theses/#user>`__",":py:meth:`thesis_service.get_user_theses <usos_api.services.ThesisService.get_user_theses>`",""
   "`users <https://apps.usos.pwr.edu.pl/developers/api/services/theses/#users>`__",":py:meth:`thesis_service.get_theses_of_users <usos_api.services.ThesisService.get_theses_of_users>`",""

tt
--

.. csv-table::
   :header: Method, Function, Notes
   :widths: 28 54 18

   "`classgroup <https://apps.usos.pwr.edu.pl/developers/api/services/tt/#classgroup>`__",":py:meth:`timetable_service.get_group_timetable <usos_api.services.TimetableService.get_group_timetable>`",""
   "`classgroup_dates <https://apps.usos.pwr.edu.pl/developers/api/services/tt/#classgroup_dates>`__",":py:meth:`timetable_service.get_group_dates <usos_api.services.TimetableService.get_group_dates>`",""
   "`classgroup_dates2 <https://apps.usos.pwr.edu.pl/developers/api/services/tt/#classgroup_dates2>`__",":py:meth:`timetable_service.get_all_group_activities <usos_api.services.TimetableService.get_all_group_activities>`",""
   "`classgroups <https://apps.usos.pwr.edu.pl/developers/api/services/tt/#classgroups>`__",":py:meth:`timetable_service.get_groups_timetable <usos_api.services.TimetableService.get_groups_timetable>`",""
   "`course_edition <https://apps.usos.pwr.edu.pl/developers/api/services/tt/#course_edition>`__",":py:meth:`timetable_service.get_course_edition_timetable <usos_api.services.TimetableService.get_course_edition_timetable>`",""
   "`course_editions <https://apps.usos.pwr.edu.pl/developers/api/services/tt/#course_editions>`__",":py:meth:`timetable_service.get_course_editions_timetable <usos_api.services.TimetableService.get_course_editions_timetable>`",""
   "`room <https://apps.usos.pwr.edu.pl/developers/api/services/tt/#room>`__",":py:meth:`timetable_service.get_room_timetable <usos_api.services.TimetableService.get_room_timetable>`",""
   "`staff <https://apps.usos.pwr.edu.pl/developers/api/services/tt/#staff>`__",":py:meth:`timetable_service.get_staff_timetable <usos_api.services.TimetableService.get_staff_timetable>`",""
   "`student <https://apps.usos.pwr.edu.pl/developers/api/services/tt/#student>`__",":py:meth:`timetable_service.get_student_timetable <usos_api.services.TimetableService.get_student_timetable>`",""
   "`upcoming_ical <https://apps.usos.pwr.edu.pl/developers/api/services/tt/#upcoming_ical>`__",":py:meth:`timetable_service.get_calendar_file <usos_api.services.TimetableService.get_calendar_file>`",""
   "`upcoming_share <https://apps.usos.pwr.edu.pl/developers/api/services/tt/#upcoming_share>`__",":py:meth:`timetable_service.get_calendar_address <usos_api.services.TimetableService.get_calendar_address>`",""
   "`user <https://apps.usos.pwr.edu.pl/developers/api/services/tt/#user>`__",":py:meth:`timetable_service.get_user_timetable <usos_api.services.TimetableService.get_user_timetable>`",""

uprefs
------

.. csv-table::
   :header: Method, Function, Notes
   :widths: 28 54 18

   "`change_preference <https://apps.usos.pwr.edu.pl/developers/api/services/uprefs/#change_preference>`__",":py:meth:`preference_service.change_preference <usos_api.services.PreferenceService.change_preference>`",""
   "`preference <https://apps.usos.pwr.edu.pl/developers/api/services/uprefs/#preference>`__",":py:meth:`preference_service.get_preference <usos_api.services.PreferenceService.get_preference>`",""
   "`preferences <https://apps.usos.pwr.edu.pl/developers/api/services/uprefs/#preferences>`__",":py:meth:`preference_service.get_preferences <usos_api.services.PreferenceService.get_preferences>`",""
   "`values <https://apps.usos.pwr.edu.pl/developers/api/services/uprefs/#values>`__","","administrator"

users
-----

.. csv-table::
   :header: Method, Function, Notes
   :widths: 28 54 18

   "`change <https://apps.usos.pwr.edu.pl/developers/api/services/users/#change>`__",":py:meth:`user_service.change_user <usos_api.services.UserService.change_user>`","beta"
   "`employment_functions <https://apps.usos.pwr.edu.pl/developers/api/services/users/#employment_functions>`__",":py:meth:`user_service.get_employment_functions <usos_api.services.UserService.get_employment_functions>`",""
   "`employment_group <https://apps.usos.pwr.edu.pl/developers/api/services/users/#employment_group>`__",":py:meth:`user_service.get_employment_group <usos_api.services.UserService.get_employment_group>`",""
   "`employment_groups_index <https://apps.usos.pwr.edu.pl/developers/api/services/users/#employment_groups_index>`__",":py:meth:`user_service.get_employment_groups_index <usos_api.services.UserService.get_employment_groups_index>`",""
   "`employment_positions <https://apps.usos.pwr.edu.pl/developers/api/services/users/#employment_positions>`__",":py:meth:`user_service.get_employment_positions <usos_api.services.UserService.get_employment_positions>`",""
   "`pesel <https://apps.usos.pwr.edu.pl/developers/api/services/users/#pesel>`__","","administrator"
   "`photo <https://apps.usos.pwr.edu.pl/developers/api/services/users/#photo>`__","","deprecated"
   "`position <https://apps.usos.pwr.edu.pl/developers/api/services/users/#position>`__",":py:meth:`user_service.get_position <usos_api.services.UserService.get_position>`",""
   "`search <https://apps.usos.pwr.edu.pl/developers/api/services/users/#search>`__","","deprecated"
   "`search2 <https://apps.usos.pwr.edu.pl/developers/api/services/users/#search2>`__",":py:meth:`user_service.search_users <usos_api.services.UserService.search_users>`",""
   "`search_by_email <https://apps.usos.pwr.edu.pl/developers/api/services/users/#search_by_email>`__","","administrator"
   "`search_current_students <https://apps.usos.pwr.edu.pl/developers/api/services/users/#search_current_students>`__","","deprecated"
   "`search_current_teachers <https://apps.usos.pwr.edu.pl/developers/api/services/users/#search_current_teachers>`__","","deprecated"
   "`search_history_affect <https://apps.usos.pwr.edu.pl/developers/api/services/users/#search_history_affect>`__",":py:meth:`user_service.add_to_search_history <usos_api.services.UserService.add_to_search_history>`",""
   "`search_staff <https://apps.usos.pwr.edu.pl/developers/api/services/users/#search_staff>`__","","deprecated"
   "`search_students <https://apps.usos.pwr.edu.pl/developers/api/services/users/#search_students>`__","","deprecated"
   "`staff_index <https://apps.usos.pwr.edu.pl/developers/api/services/users/#staff_index>`__",":py:meth:`user_service.get_staff_index <usos_api.services.UserService.get_staff_index>`",""
   "`student_index <https://apps.usos.pwr.edu.pl/developers/api/services/users/#student_index>`__",":py:meth:`user_service.get_student_index <usos_api.services.UserService.get_student_index>`",""
   "`student_programmes <https://apps.usos.pwr.edu.pl/developers/api/services/users/#student_programmes>`__","","deprecated"
   "`user <https://apps.usos.pwr.edu.pl/developers/api/services/users/#user>`__",":py:meth:`user_service.get_user <usos_api.services.UserService.get_user>`",""
   "`user2 <https://apps.usos.pwr.edu.pl/developers/api/services/users/#user2>`__","",""
   "`users <https://apps.usos.pwr.edu.pl/developers/api/services/users/#users>`__",":py:meth:`user_service.get_users <usos_api.services.UserService.get_users>`",""
