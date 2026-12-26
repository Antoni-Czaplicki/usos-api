.. Written by scripts/reference.py docs, do not edit.

Coverage
========

The reference of https://apps.usos.pwr.edu.pl/ (version 7.3.1.1-2, 2026-12-25) has 598 methods.
470 of them can be used by an ordinary application and are not deprecated.
450 of these have their own function. Every other method can be called with
:meth:`client.call() <usos_api.client.USOSClient.call>`.

Notes: *beta* methods may change; *administrator* methods need a consumer key with administrative rights;
*n* / 45 is the number of installations that have the method, given when some do not have it.

adm_documents
-------------

.. csv-table::
   :header: Method, Function, Notes
   :widths: 35 45 20

   "`document <https://apps.usos.pwr.edu.pl/developers/api/services/adm_documents/#document>`__","``document_service.get_document``",""
   "`generate_code <https://apps.usos.pwr.edu.pl/developers/api/services/adm_documents/#generate_code>`__","``document_service.send_code``",""
   "`get_upd <https://apps.usos.pwr.edu.pl/developers/api/services/adm_documents/#get_upd>`__","``document_service.get_delivery_confirmation``",""
   "`get_upo <https://apps.usos.pwr.edu.pl/developers/api/services/adm_documents/#get_upo>`__","``document_service.get_receipt``",""
   "`receive <https://apps.usos.pwr.edu.pl/developers/api/services/adm_documents/#receive>`__","``document_service.receive_document``",""
   "`user_documents <https://apps.usos.pwr.edu.pl/developers/api/services/adm_documents/#user_documents>`__","``document_service.get_documents``",""

apiref
------

.. csv-table::
   :header: Method, Function, Notes
   :widths: 35 45 20

   "`method <https://apps.usos.pwr.edu.pl/developers/api/services/apiref/#method>`__","``api_documentation_service.get_method_info``",""
   "`method_index <https://apps.usos.pwr.edu.pl/developers/api/services/apiref/#method_index>`__","``api_documentation_service.get_method_index``",""
   "`module <https://apps.usos.pwr.edu.pl/developers/api/services/apiref/#module>`__","``api_documentation_service.get_module_info``",""
   "`scopes <https://apps.usos.pwr.edu.pl/developers/api/services/apiref/#scopes>`__","``api_documentation_service.get_scopes``",""

apisrv
------

.. csv-table::
   :header: Method, Function, Notes
   :widths: 35 45 20

   "`consumer <https://apps.usos.pwr.edu.pl/developers/api/services/apisrv/#consumer>`__","``api_server_service.get_consumer_info``",""
   "`installation <https://apps.usos.pwr.edu.pl/developers/api/services/apisrv/#installation>`__","``detect_installation``",""
   "`installations <https://apps.usos.pwr.edu.pl/developers/api/services/apisrv/#installations>`__","``api_server_service.get_installations``",""
   "`mobile_usos_config <https://apps.usos.pwr.edu.pl/developers/api/services/apisrv/#mobile_usos_config>`__","``api_server_service.get_mobile_usos_config``","38 / 45"
   "`now <https://apps.usos.pwr.edu.pl/developers/api/services/apisrv/#now>`__","``api_server_service.get_server_time``, ``test_connection``",""

apistlog
--------

.. csv-table::
   :header: Method, Function, Notes
   :widths: 35 45 20

   "`formatted <https://apps.usos.pwr.edu.pl/developers/api/services/apistlog/#formatted>`__","","administrator, beta"
   "`raw <https://apps.usos.pwr.edu.pl/developers/api/services/apistlog/#raw>`__","","administrator, beta"

attendance
----------

.. csv-table::
   :header: Method, Function, Notes
   :widths: 35 45 20

   "`attendance <https://apps.usos.pwr.edu.pl/developers/api/services/attendance/#attendance>`__","``attendance_service.get_attendances``","beta"
   "`attendance_list <https://apps.usos.pwr.edu.pl/developers/api/services/attendance/#attendance_list>`__","","deprecated"
   "`attendance_list2 <https://apps.usos.pwr.edu.pl/developers/api/services/attendance/#attendance_list2>`__","``attendance_service.get_attendance_list``","beta, 41 / 45"
   "`attendance_lists <https://apps.usos.pwr.edu.pl/developers/api/services/attendance/#attendance_lists>`__","","deprecated"
   "`attendance_lists2 <https://apps.usos.pwr.edu.pl/developers/api/services/attendance/#attendance_lists2>`__","``attendance_service.get_attendance_lists``","beta, 41 / 45"
   "`attendance_registration_config <https://apps.usos.pwr.edu.pl/developers/api/services/attendance/#attendance_registration_config>`__","``attendance_service.get_registration_config``","beta, 17 / 45"
   "`attendance_summaries <https://apps.usos.pwr.edu.pl/developers/api/services/attendance/#attendance_summaries>`__","``attendance_service.get_summaries``","beta, 41 / 45"
   "`change_list_mode <https://apps.usos.pwr.edu.pl/developers/api/services/attendance/#change_list_mode>`__","``attendance_service.change_list_mode``","beta"
   "`course_unit <https://apps.usos.pwr.edu.pl/developers/api/services/attendance/#course_unit>`__","``attendance_service.get_lists_of_course_unit``","beta, 41 / 45"
   "`create_attendance_list <https://apps.usos.pwr.edu.pl/developers/api/services/attendance/#create_attendance_list>`__","``attendance_service.create_attendance_list``","beta"
   "`create_from_tt <https://apps.usos.pwr.edu.pl/developers/api/services/attendance/#create_from_tt>`__","","deprecated"
   "`create_from_tt2 <https://apps.usos.pwr.edu.pl/developers/api/services/attendance/#create_from_tt2>`__","``attendance_service.create_lists_from_timetable``","beta, 41 / 45"
   "`delete_attendance <https://apps.usos.pwr.edu.pl/developers/api/services/attendance/#delete_attendance>`__","``attendance_service.delete_attendance``","beta, 41 / 45"
   "`delete_list <https://apps.usos.pwr.edu.pl/developers/api/services/attendance/#delete_list>`__","``attendance_service.delete_attendance_list``","beta"
   "`get_qr_code <https://apps.usos.pwr.edu.pl/developers/api/services/attendance/#get_qr_code>`__","``attendance_service.get_qr_code``","beta, 17 / 45"
   "`group <https://apps.usos.pwr.edu.pl/developers/api/services/attendance/#group>`__","","deprecated"
   "`group2 <https://apps.usos.pwr.edu.pl/developers/api/services/attendance/#group2>`__","``attendance_service.get_lists_of_group``","beta, 41 / 45"
   "`register_attendance <https://apps.usos.pwr.edu.pl/developers/api/services/attendance/#register_attendance>`__","``attendance_service.register_attendance``","beta, 17 / 45"
   "`student_attendances <https://apps.usos.pwr.edu.pl/developers/api/services/attendance/#student_attendances>`__","``attendance_service.get_student_attendances``","beta, 41 / 45"
   "`update_attendance <https://apps.usos.pwr.edu.pl/developers/api/services/attendance/#update_attendance>`__","``attendance_service.update_attendance``","beta"
   "`update_attendance_registration_config <https://apps.usos.pwr.edu.pl/developers/api/services/attendance/#update_attendance_registration_config>`__","``attendance_service.update_registration_config``","beta, 17 / 45"
   "`update_attendances <https://apps.usos.pwr.edu.pl/developers/api/services/attendance/#update_attendances>`__","``attendance_service.update_attendances``","beta, 41 / 45"
   "`update_student_attendances <https://apps.usos.pwr.edu.pl/developers/api/services/attendance/#update_student_attendances>`__","``attendance_service.update_student_attendances``","beta, 41 / 45"
   "`user <https://apps.usos.pwr.edu.pl/developers/api/services/attendance/#user>`__","","deprecated"
   "`user2 <https://apps.usos.pwr.edu.pl/developers/api/services/attendance/#user2>`__","``attendance_service.get_lists_of_lecturer``","beta, 41 / 45"

blobbox
-------

.. csv-table::
   :header: Method, Function, Notes
   :widths: 35 45 20

   "`blob <https://apps.usos.pwr.edu.pl/developers/api/services/blobbox/#blob>`__","","administrator"
   "`blobs <https://apps.usos.pwr.edu.pl/developers/api/services/blobbox/#blobs>`__","","administrator"
   "`chmod <https://apps.usos.pwr.edu.pl/developers/api/services/blobbox/#chmod>`__","","administrator"
   "`consumer <https://apps.usos.pwr.edu.pl/developers/api/services/blobbox/#consumer>`__","","administrator"
   "`delete <https://apps.usos.pwr.edu.pl/developers/api/services/blobbox/#delete>`__","","administrator"
   "`get <https://apps.usos.pwr.edu.pl/developers/api/services/blobbox/#get>`__","``file_service.get_file``",""
   "`inspect_blob <https://apps.usos.pwr.edu.pl/developers/api/services/blobbox/#inspect_blob>`__","``file_service.get_content_type``","beta"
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
   :widths: 35 45 20

   "`calendar_event <https://apps.usos.pwr.edu.pl/developers/api/services/calendar/#calendar_event>`__","``calendar_service.get_event``","beta"
   "`search <https://apps.usos.pwr.edu.pl/developers/api/services/calendar/#search>`__","``calendar_service.search_events``","beta"

cards
-----

.. csv-table::
   :header: Method, Function, Notes
   :widths: 35 45 20

   "`card <https://apps.usos.pwr.edu.pl/developers/api/services/cards/#card>`__","","administrator"
   "`check_orders_status <https://apps.usos.pwr.edu.pl/developers/api/services/cards/#check_orders_status>`__","","administrator"
   "`make_mcard_order <https://apps.usos.pwr.edu.pl/developers/api/services/cards/#make_mcard_order>`__","``card_service.order_mobile_card``",""
   "`mark_student_card_prolonged <https://apps.usos.pwr.edu.pl/developers/api/services/cards/#mark_student_card_prolonged>`__","","administrator"
   "`mcard <https://apps.usos.pwr.edu.pl/developers/api/services/cards/#mcard>`__","","deprecated"
   "`mcard2 <https://apps.usos.pwr.edu.pl/developers/api/services/cards/#mcard2>`__","``card_service.get_mobile_card``",""
   "`mcard_order <https://apps.usos.pwr.edu.pl/developers/api/services/cards/#mcard_order>`__","","deprecated"
   "`mcard_order2 <https://apps.usos.pwr.edu.pl/developers/api/services/cards/#mcard_order2>`__","``card_service.get_mobile_card_order``",""
   "`revoke_mcard <https://apps.usos.pwr.edu.pl/developers/api/services/cards/#revoke_mcard>`__","``card_service.revoke_mobile_card``",""
   "`student_card_data <https://apps.usos.pwr.edu.pl/developers/api/services/cards/#student_card_data>`__","","administrator"
   "`user <https://apps.usos.pwr.edu.pl/developers/api/services/cards/#user>`__","``card_service.get_cards``",""
   "`user_cards <https://apps.usos.pwr.edu.pl/developers/api/services/cards/#user_cards>`__","``card_service.get_cards_data``",""

committees
----------

.. csv-table::
   :header: Method, Function, Notes
   :widths: 35 45 20

   "`committee <https://apps.usos.pwr.edu.pl/developers/api/services/committees/#committee>`__","``committee_service.get_committee``","beta, 43 / 45"
   "`committees_index <https://apps.usos.pwr.edu.pl/developers/api/services/committees/#committees_index>`__","``committee_service.get_committees``","beta, 43 / 45"
   "`function <https://apps.usos.pwr.edu.pl/developers/api/services/committees/#function>`__","``committee_service.get_function``","beta, 43 / 45"
   "`member <https://apps.usos.pwr.edu.pl/developers/api/services/committees/#member>`__","","administrator, beta, 43 / 45"

courses
-------

.. csv-table::
   :header: Method, Function, Notes
   :widths: 35 45 20

   "`classtype <https://apps.usos.pwr.edu.pl/developers/api/services/courses/#classtype>`__","``course_service.get_class_type``",""
   "`classtypes_index <https://apps.usos.pwr.edu.pl/developers/api/services/courses/#classtypes_index>`__","``course_service.get_class_types_index``",""
   "`coordinator <https://apps.usos.pwr.edu.pl/developers/api/services/courses/#coordinator>`__","``course_service.get_coordinated_course_editions``",""
   "`course <https://apps.usos.pwr.edu.pl/developers/api/services/courses/#course>`__","``course_service.get_course``",""
   "`course2 <https://apps.usos.pwr.edu.pl/developers/api/services/courses/#course2>`__","",""
   "`course_edition <https://apps.usos.pwr.edu.pl/developers/api/services/courses/#course_edition>`__","``course_service.get_course_edition``",""
   "`course_edition2 <https://apps.usos.pwr.edu.pl/developers/api/services/courses/#course_edition2>`__","``course_service.get_course_edition_with_units``",""
   "`course_unit <https://apps.usos.pwr.edu.pl/developers/api/services/courses/#course_unit>`__","``course_service.get_course_unit_with_groups``",""
   "`courses <https://apps.usos.pwr.edu.pl/developers/api/services/courses/#courses>`__","``course_service.get_courses``",""
   "`is_coordinator <https://apps.usos.pwr.edu.pl/developers/api/services/courses/#is_coordinator>`__","``course_service.is_coordinator``",""
   "`is_lecturer <https://apps.usos.pwr.edu.pl/developers/api/services/courses/#is_lecturer>`__","``course_service.is_lecturer``",""
   "`is_participant <https://apps.usos.pwr.edu.pl/developers/api/services/courses/#is_participant>`__","``course_service.is_participant``",""
   "`search <https://apps.usos.pwr.edu.pl/developers/api/services/courses/#search>`__","``course_service.search_courses``",""
   "`unit <https://apps.usos.pwr.edu.pl/developers/api/services/courses/#unit>`__","``course_service.get_course_unit``",""
   "`units <https://apps.usos.pwr.edu.pl/developers/api/services/courses/#units>`__","``course_service.get_course_units``",""
   "`user <https://apps.usos.pwr.edu.pl/developers/api/services/courses/#user>`__","``course_service.get_user_course_editions``","beta"
   "`user_ects_points <https://apps.usos.pwr.edu.pl/developers/api/services/courses/#user_ects_points>`__","``course_service.get_user_courses_ects``",""

credits
-------

.. csv-table::
   :header: Method, Function, Notes
   :widths: 35 45 20

   "`student_programme <https://apps.usos.pwr.edu.pl/developers/api/services/credits/#student_programme>`__","","administrator"
   "`used_sum <https://apps.usos.pwr.edu.pl/developers/api/services/credits/#used_sum>`__","``programme_service.get_used_credits``",""

crstests
--------

.. csv-table::
   :header: Method, Function, Notes
   :widths: 35 45 20

   "`all_user_grades <https://apps.usos.pwr.edu.pl/developers/api/services/crstests/#all_user_grades>`__","","administrator, beta"
   "`all_user_points <https://apps.usos.pwr.edu.pl/developers/api/services/crstests/#all_user_points>`__","","administrator, beta"
   "`change_folder_node_permissions <https://apps.usos.pwr.edu.pl/developers/api/services/crstests/#change_folder_node_permissions>`__","``course_test_service.update_folder_permissions``","beta"
   "`change_folder_node_properties <https://apps.usos.pwr.edu.pl/developers/api/services/crstests/#change_folder_node_properties>`__","``course_test_service.update_folder``","beta"
   "`change_grade_node_permissions <https://apps.usos.pwr.edu.pl/developers/api/services/crstests/#change_grade_node_permissions>`__","``course_test_service.update_grade_node_permissions``","beta"
   "`change_grade_node_properties <https://apps.usos.pwr.edu.pl/developers/api/services/crstests/#change_grade_node_properties>`__","``course_test_service.update_grade_node``","beta"
   "`change_root_node_permissions <https://apps.usos.pwr.edu.pl/developers/api/services/crstests/#change_root_node_permissions>`__","``course_test_service.update_test_permissions``","beta"
   "`change_root_node_properties <https://apps.usos.pwr.edu.pl/developers/api/services/crstests/#change_root_node_properties>`__","``course_test_service.update_test``","beta"
   "`change_task_node_permissions <https://apps.usos.pwr.edu.pl/developers/api/services/crstests/#change_task_node_permissions>`__","``course_test_service.update_task_permissions``","beta"
   "`change_task_node_properties <https://apps.usos.pwr.edu.pl/developers/api/services/crstests/#change_task_node_properties>`__","``course_test_service.update_task``","beta"
   "`connect_template_to_course_edition <https://apps.usos.pwr.edu.pl/developers/api/services/crstests/#connect_template_to_course_edition>`__","","administrator, beta"
   "`course_test <https://apps.usos.pwr.edu.pl/developers/api/services/crstests/#course_test>`__","``course_test_service.get_test``",""
   "`create_folder_node <https://apps.usos.pwr.edu.pl/developers/api/services/crstests/#create_folder_node>`__","","administrator, beta"
   "`create_grade_node <https://apps.usos.pwr.edu.pl/developers/api/services/crstests/#create_grade_node>`__","","administrator, beta"
   "`create_root_node <https://apps.usos.pwr.edu.pl/developers/api/services/crstests/#create_root_node>`__","","administrator, beta"
   "`create_task_node <https://apps.usos.pwr.edu.pl/developers/api/services/crstests/#create_task_node>`__","","administrator, beta"
   "`delete_subtree <https://apps.usos.pwr.edu.pl/developers/api/services/crstests/#delete_subtree>`__","","administrator, beta"
   "`duplicate_subtree <https://apps.usos.pwr.edu.pl/developers/api/services/crstests/#duplicate_subtree>`__","","administrator, beta"
   "`duplicate_tree <https://apps.usos.pwr.edu.pl/developers/api/services/crstests/#duplicate_tree>`__","","administrator, beta"
   "`examinee <https://apps.usos.pwr.edu.pl/developers/api/services/crstests/#examinee>`__","``course_test_service.get_tests_of_student``",""
   "`folder_node <https://apps.usos.pwr.edu.pl/developers/api/services/crstests/#folder_node>`__","","beta"
   "`folder_node_details <https://apps.usos.pwr.edu.pl/developers/api/services/crstests/#folder_node_details>`__","``course_test_service.get_folder_details``",""
   "`grade_node <https://apps.usos.pwr.edu.pl/developers/api/services/crstests/#grade_node>`__","","beta"
   "`grade_node_details <https://apps.usos.pwr.edu.pl/developers/api/services/crstests/#grade_node_details>`__","``course_test_service.get_grade_details``",""
   "`groups <https://apps.usos.pwr.edu.pl/developers/api/services/crstests/#groups>`__","``course_test_service.get_groups``","beta"
   "`lecturer <https://apps.usos.pwr.edu.pl/developers/api/services/crstests/#lecturer>`__","","beta"
   "`lecturer2 <https://apps.usos.pwr.edu.pl/developers/api/services/crstests/#lecturer2>`__","``course_test_service.get_lecturer_tests``",""
   "`move_node <https://apps.usos.pwr.edu.pl/developers/api/services/crstests/#move_node>`__","","administrator, beta"
   "`node <https://apps.usos.pwr.edu.pl/developers/api/services/crstests/#node>`__","","deprecated"
   "`node2 <https://apps.usos.pwr.edu.pl/developers/api/services/crstests/#node2>`__","``course_test_service.get_node``",""
   "`node_grades <https://apps.usos.pwr.edu.pl/developers/api/services/crstests/#node_grades>`__","","administrator, beta"
   "`node_points <https://apps.usos.pwr.edu.pl/developers/api/services/crstests/#node_points>`__","","administrator, beta"
   "`node_stats <https://apps.usos.pwr.edu.pl/developers/api/services/crstests/#node_stats>`__","``course_test_service.get_node_stats``",""
   "`participant <https://apps.usos.pwr.edu.pl/developers/api/services/crstests/#participant>`__","","beta"
   "`participant2 <https://apps.usos.pwr.edu.pl/developers/api/services/crstests/#participant2>`__","``course_test_service.get_student_tests``",""
   "`public_templates <https://apps.usos.pwr.edu.pl/developers/api/services/crstests/#public_templates>`__","``course_test_service.get_public_templates``","beta"
   "`root_node <https://apps.usos.pwr.edu.pl/developers/api/services/crstests/#root_node>`__","","beta"
   "`root_nodes <https://apps.usos.pwr.edu.pl/developers/api/services/crstests/#root_nodes>`__","","beta"
   "`student_grade <https://apps.usos.pwr.edu.pl/developers/api/services/crstests/#student_grade>`__","``course_test_service.get_grade``",""
   "`student_point <https://apps.usos.pwr.edu.pl/developers/api/services/crstests/#student_point>`__","``course_test_service.get_points``",""
   "`subscribe <https://apps.usos.pwr.edu.pl/developers/api/services/crstests/#subscribe>`__","``course_test_service.subscribe``","beta"
   "`task_node <https://apps.usos.pwr.edu.pl/developers/api/services/crstests/#task_node>`__","","beta"
   "`task_node_details <https://apps.usos.pwr.edu.pl/developers/api/services/crstests/#task_node_details>`__","``course_test_service.get_task_details``",""
   "`test_algorithm <https://apps.usos.pwr.edu.pl/developers/api/services/crstests/#test_algorithm>`__","``course_test_service.test_algorithm``","41 / 45"
   "`unsubscribe <https://apps.usos.pwr.edu.pl/developers/api/services/crstests/#unsubscribe>`__","``course_test_service.unsubscribe``","beta"
   "`update_grades <https://apps.usos.pwr.edu.pl/developers/api/services/crstests/#update_grades>`__","``course_test_service.update_grades``","beta"
   "`update_points <https://apps.usos.pwr.edu.pl/developers/api/services/crstests/#update_points>`__","``course_test_service.update_points``","beta"
   "`user_grade <https://apps.usos.pwr.edu.pl/developers/api/services/crstests/#user_grade>`__","","beta"
   "`user_grade_modified <https://apps.usos.pwr.edu.pl/developers/api/services/crstests/#user_grade_modified>`__","","administrator, beta"
   "`user_grades <https://apps.usos.pwr.edu.pl/developers/api/services/crstests/#user_grades>`__","``course_test_service.get_grades_of_nodes``","beta"
   "`user_grades_modified <https://apps.usos.pwr.edu.pl/developers/api/services/crstests/#user_grades_modified>`__","","administrator, beta"
   "`user_point <https://apps.usos.pwr.edu.pl/developers/api/services/crstests/#user_point>`__","","beta"
   "`user_point_modified <https://apps.usos.pwr.edu.pl/developers/api/services/crstests/#user_point_modified>`__","","administrator, beta"
   "`user_points <https://apps.usos.pwr.edu.pl/developers/api/services/crstests/#user_points>`__","``course_test_service.get_points_of_nodes``","beta"
   "`user_points_modified <https://apps.usos.pwr.edu.pl/developers/api/services/crstests/#user_points_modified>`__","","administrator, beta"

csgroups
--------

.. csv-table::
   :header: Method, Function, Notes
   :widths: 35 45 20

   "`create <https://apps.usos.pwr.edu.pl/developers/api/services/csgroups/#create>`__","``user_group_service.create_custom_group``","beta"
   "`custom_group <https://apps.usos.pwr.edu.pl/developers/api/services/csgroups/#custom_group>`__","``user_group_service.get_custom_group``","beta"
   "`custom_groups <https://apps.usos.pwr.edu.pl/developers/api/services/csgroups/#custom_groups>`__","``user_group_service.get_custom_groups``","beta"
   "`delete <https://apps.usos.pwr.edu.pl/developers/api/services/csgroups/#delete>`__","``user_group_service.delete_custom_groups``","beta"
   "`update <https://apps.usos.pwr.edu.pl/developers/api/services/csgroups/#update>`__","``user_group_service.update_custom_group``","beta"
   "`user <https://apps.usos.pwr.edu.pl/developers/api/services/csgroups/#user>`__","``user_group_service.get_custom_groups_of_user``","beta"

emrex
-----

.. csv-table::
   :header: Method, Function, Notes
   :widths: 35 45 20

   "`delete_elmo <https://apps.usos.pwr.edu.pl/developers/api/services/emrex/#delete_elmo>`__","","administrator, beta"
   "`get_elmo <https://apps.usos.pwr.edu.pl/developers/api/services/emrex/#get_elmo>`__","","administrator, beta"
   "`put_elmo <https://apps.usos.pwr.edu.pl/developers/api/services/emrex/#put_elmo>`__","","administrator, beta"
   "`save_as_document <https://apps.usos.pwr.edu.pl/developers/api/services/emrex/#save_as_document>`__","","administrator, beta"

events
------

.. csv-table::
   :header: Method, Function, Notes
   :widths: 35 45 20

   "`notifier_status <https://apps.usos.pwr.edu.pl/developers/api/services/events/#notifier_status>`__","``notification_service.get_notifier_status``","beta"
   "`register_fcm_token <https://apps.usos.pwr.edu.pl/developers/api/services/events/#register_fcm_token>`__","``notification_service.register_device``","beta"
   "`registered_fcm_tokens <https://apps.usos.pwr.edu.pl/developers/api/services/events/#registered_fcm_tokens>`__","``notification_service.get_devices``","beta"
   "`subscribe_event <https://apps.usos.pwr.edu.pl/developers/api/services/events/#subscribe_event>`__","``notification_service.subscribe``","beta"
   "`subscriptions <https://apps.usos.pwr.edu.pl/developers/api/services/events/#subscriptions>`__","``notification_service.get_subscriptions``","beta"
   "`test_my_fcm <https://apps.usos.pwr.edu.pl/developers/api/services/events/#test_my_fcm>`__","``notification_service.send_test_notification``","beta"
   "`unsubscribe <https://apps.usos.pwr.edu.pl/developers/api/services/events/#unsubscribe>`__","``notification_service.unsubscribe``","beta"

events2
-------

.. csv-table::
   :header: Method, Function, Notes
   :widths: 35 45 20

   "`add_recipient <https://apps.usos.pwr.edu.pl/developers/api/services/events2/#add_recipient>`__","``notification_service.add_recipient``",""
   "`delete_recipient <https://apps.usos.pwr.edu.pl/developers/api/services/events2/#delete_recipient>`__","``notification_service.delete_recipient``",""
   "`delete_statement <https://apps.usos.pwr.edu.pl/developers/api/services/events2/#delete_statement>`__","``notification_service.delete_statement``",""
   "`distribution_channel <https://apps.usos.pwr.edu.pl/developers/api/services/events2/#distribution_channel>`__","``notification_service.get_distribution_channel``",""
   "`event_channel <https://apps.usos.pwr.edu.pl/developers/api/services/events2/#event_channel>`__","``notification_service.get_event_channel``",""
   "`event_channel_preference <https://apps.usos.pwr.edu.pl/developers/api/services/events2/#event_channel_preference>`__","``notification_service.get_event_channel_preference``",""
   "`event_preference <https://apps.usos.pwr.edu.pl/developers/api/services/events2/#event_preference>`__","``notification_service.get_user_preference``",""
   "`event_type <https://apps.usos.pwr.edu.pl/developers/api/services/events2/#event_type>`__","``notification_service.get_event_type``",""
   "`event_type_schedule <https://apps.usos.pwr.edu.pl/developers/api/services/events2/#event_type_schedule>`__","``notification_service.get_event_type_schedule``",""
   "`event_types_index <https://apps.usos.pwr.edu.pl/developers/api/services/events2/#event_types_index>`__","``notification_service.get_event_types_index``",""
   "`generate_one_time_code <https://apps.usos.pwr.edu.pl/developers/api/services/events2/#generate_one_time_code>`__","",""
   "`generate_one_time_code2 <https://apps.usos.pwr.edu.pl/developers/api/services/events2/#generate_one_time_code2>`__","``notification_service.send_one_time_code``",""
   "`latest_notifications <https://apps.usos.pwr.edu.pl/developers/api/services/events2/#latest_notifications>`__","``notification_service.get_latest_notifications``",""
   "`notification_channels_index <https://apps.usos.pwr.edu.pl/developers/api/services/events2/#notification_channels_index>`__","``notification_service.get_channels_index``",""
   "`notifications_schedule <https://apps.usos.pwr.edu.pl/developers/api/services/events2/#notifications_schedule>`__","``notification_service.get_schedule``",""
   "`notifications_schedule_index <https://apps.usos.pwr.edu.pl/developers/api/services/events2/#notifications_schedule_index>`__","``notification_service.get_schedules_index``",""
   "`personalized_statements <https://apps.usos.pwr.edu.pl/developers/api/services/events2/#personalized_statements>`__","``notification_service.get_statements``",""
   "`search_statements <https://apps.usos.pwr.edu.pl/developers/api/services/events2/#search_statements>`__","``notification_service.search_statements``",""
   "`send_notification <https://apps.usos.pwr.edu.pl/developers/api/services/events2/#send_notification>`__","","administrator"
   "`statement <https://apps.usos.pwr.edu.pl/developers/api/services/events2/#statement>`__","``notification_service.get_statement``",""
   "`update_event_channel <https://apps.usos.pwr.edu.pl/developers/api/services/events2/#update_event_channel>`__","",""
   "`update_event_schedule <https://apps.usos.pwr.edu.pl/developers/api/services/events2/#update_event_schedule>`__","",""
   "`update_event_type <https://apps.usos.pwr.edu.pl/developers/api/services/events2/#update_event_type>`__","",""
   "`update_statement <https://apps.usos.pwr.edu.pl/developers/api/services/events2/#update_statement>`__","",""
   "`update_user_preference <https://apps.usos.pwr.edu.pl/developers/api/services/events2/#update_user_preference>`__","",""
   "`user_preferences <https://apps.usos.pwr.edu.pl/developers/api/services/events2/#user_preferences>`__","``notification_service.get_user_preferences``",""
   "`validate_one_time_code <https://apps.usos.pwr.edu.pl/developers/api/services/events2/#validate_one_time_code>`__","``notification_service.check_one_time_code``",""

examrep
-------

.. csv-table::
   :header: Method, Function, Notes
   :widths: 35 45 20

   "`course_edition <https://apps.usos.pwr.edu.pl/developers/api/services/examrep/#course_edition>`__","``exam_report_service.get_course_edition_exam_report``","deprecated"
   "`course_edition2 <https://apps.usos.pwr.edu.pl/developers/api/services/examrep/#course_edition2>`__","``exam_report_service.get_course_edition_exam_reports``",""
   "`exam <https://apps.usos.pwr.edu.pl/developers/api/services/examrep/#exam>`__","``exam_report_service.get_legacy_exam_report``",""
   "`exam_session <https://apps.usos.pwr.edu.pl/developers/api/services/examrep/#exam_session>`__","``exam_report_service.get_legacy_exam_session``",""
   "`user <https://apps.usos.pwr.edu.pl/developers/api/services/examrep/#user>`__","``exam_report_service.get_legacy_user_exam_reports``",""
   "`user2 <https://apps.usos.pwr.edu.pl/developers/api/services/examrep/#user2>`__","``exam_report_service.get_raw_user_exam_reports``",""

examrep2
--------

.. csv-table::
   :header: Method, Function, Notes
   :widths: 35 45 20

   "`class_group <https://apps.usos.pwr.edu.pl/developers/api/services/examrep2/#class_group>`__","``exam_report_service.get_class_group``",""
   "`examinee <https://apps.usos.pwr.edu.pl/developers/api/services/examrep2/#examinee>`__","``exam_report_service.get_examinee_exam_reports``",""
   "`examrep <https://apps.usos.pwr.edu.pl/developers/api/services/examrep2/#examrep>`__","``exam_report_service.get_exam_report``",""
   "`examrep_session <https://apps.usos.pwr.edu.pl/developers/api/services/examrep2/#examrep_session>`__","``exam_report_service.get_exam_report_session``",""
   "`examrep_session_access <https://apps.usos.pwr.edu.pl/developers/api/services/examrep2/#examrep_session_access>`__","``exam_report_service.get_exam_report_session_access``",""
   "`examrep_type <https://apps.usos.pwr.edu.pl/developers/api/services/examrep2/#examrep_type>`__","``exam_report_service.get_exam_report_type``",""
   "`grade_type <https://apps.usos.pwr.edu.pl/developers/api/services/examrep2/#grade_type>`__","``exam_report_service.get_grade_type``",""
   "`grade_value <https://apps.usos.pwr.edu.pl/developers/api/services/examrep2/#grade_value>`__","``exam_report_service.get_grade_value``",""
   "`grader <https://apps.usos.pwr.edu.pl/developers/api/services/examrep2/#grader>`__","``exam_report_service.get_grader_exam_reports``",""
   "`student_grade <https://apps.usos.pwr.edu.pl/developers/api/services/examrep2/#student_grade>`__","``exam_report_service.get_student_grade``",""
   "`student_grades <https://apps.usos.pwr.edu.pl/developers/api/services/examrep2/#student_grades>`__","``exam_report_service.get_student_grades``",""
   "`update_student_grade <https://apps.usos.pwr.edu.pl/developers/api/services/examrep2/#update_student_grade>`__","``exam_report_service.update_student_grade``","beta"
   "`user_grade <https://apps.usos.pwr.edu.pl/developers/api/services/examrep2/#user_grade>`__","``exam_report_service.get_user_grade``",""

exams
-----

.. csv-table::
   :header: Method, Function, Notes
   :widths: 35 45 20

   "`active_examination_sessions <https://apps.usos.pwr.edu.pl/developers/api/services/exams/#active_examination_sessions>`__","","administrator, beta"
   "`administrator <https://apps.usos.pwr.edu.pl/developers/api/services/exams/#administrator>`__","``exam_service.get_administered_sessions``","beta"
   "`batch_register_exam <https://apps.usos.pwr.edu.pl/developers/api/services/exams/#batch_register_exam>`__","","administrator, beta"
   "`batch_registration <https://apps.usos.pwr.edu.pl/developers/api/services/exams/#batch_registration>`__","","administrator, beta"
   "`batch_unregister_exam <https://apps.usos.pwr.edu.pl/developers/api/services/exams/#batch_unregister_exam>`__","","administrator, beta"
   "`condition <https://apps.usos.pwr.edu.pl/developers/api/services/exams/#condition>`__","``exam_service.get_admission_condition``","beta"
   "`exam <https://apps.usos.pwr.edu.pl/developers/api/services/exams/#exam>`__","``exam_service.get_exam``","beta"
   "`exam_group <https://apps.usos.pwr.edu.pl/developers/api/services/exams/#exam_group>`__","``exam_service.get_exam_group_with_attendees``","beta"
   "`examination_session <https://apps.usos.pwr.edu.pl/developers/api/services/exams/#examination_session>`__","``exam_service.get_examination_session``","beta"
   "`examination_sessions <https://apps.usos.pwr.edu.pl/developers/api/services/exams/#examination_sessions>`__","``exam_service.get_examination_sessions``","beta"
   "`exams <https://apps.usos.pwr.edu.pl/developers/api/services/exams/#exams>`__","``exam_service.get_exams``","beta"
   "`faculty_examination_sessions <https://apps.usos.pwr.edu.pl/developers/api/services/exams/#faculty_examination_sessions>`__","","administrator, beta"
   "`group <https://apps.usos.pwr.edu.pl/developers/api/services/exams/#group>`__","``exam_service.get_exam_group``","beta"
   "`search_exams_registrations <https://apps.usos.pwr.edu.pl/developers/api/services/exams/#search_exams_registrations>`__","``exam_service.search_exams``","beta"
   "`slot <https://apps.usos.pwr.edu.pl/developers/api/services/exams/#slot>`__","``exam_service.get_exam_slot``","beta"
   "`student_exams <https://apps.usos.pwr.edu.pl/developers/api/services/exams/#student_exams>`__","``exam_service.get_student_exams``","beta"
   "`user <https://apps.usos.pwr.edu.pl/developers/api/services/exams/#user>`__","","administrator, beta"

fac
---

.. csv-table::
   :header: Method, Function, Notes
   :widths: 35 45 20

   "`factsheet_get <https://apps.usos.pwr.edu.pl/developers/api/services/fac/#factsheet_get>`__","``faculty_service.get_factsheet``",""
   "`faculties <https://apps.usos.pwr.edu.pl/developers/api/services/fac/#faculties>`__","``faculty_service.get_faculties``",""
   "`faculty <https://apps.usos.pwr.edu.pl/developers/api/services/fac/#faculty>`__","``faculty_service.get_faculty``",""
   "`resolve_facpattern <https://apps.usos.pwr.edu.pl/developers/api/services/fac/#resolve_facpattern>`__","``faculty_service.resolve_faculty_pattern``",""
   "`search <https://apps.usos.pwr.edu.pl/developers/api/services/fac/#search>`__","``faculty_service.search_faculties``",""
   "`subfaculties_deep <https://apps.usos.pwr.edu.pl/developers/api/services/fac/#subfaculties_deep>`__","``faculty_service.get_subfaculty_ids``",""

facperms
--------

.. csv-table::
   :header: Method, Function, Notes
   :widths: 35 45 20

   "`delete <https://apps.usos.pwr.edu.pl/developers/api/services/facperms/#delete>`__","","administrator, beta"
   "`effective_fac_ids <https://apps.usos.pwr.edu.pl/developers/api/services/facperms/#effective_fac_ids>`__","","administrator, beta"
   "`fpclass <https://apps.usos.pwr.edu.pl/developers/api/services/facperms/#fpclass>`__","``faculty_service.get_permission``","beta"
   "`fpclass_index <https://apps.usos.pwr.edu.pl/developers/api/services/facperms/#fpclass_index>`__","``faculty_service.get_permissions_index``","beta"
   "`fpclasses <https://apps.usos.pwr.edu.pl/developers/api/services/facperms/#fpclasses>`__","``faculty_service.get_permissions``","beta"
   "`has_facperm <https://apps.usos.pwr.edu.pl/developers/api/services/facperms/#has_facperm>`__","``faculty_service.has_permission``","beta"
   "`replace <https://apps.usos.pwr.edu.pl/developers/api/services/facperms/#replace>`__","","administrator, beta"
   "`select <https://apps.usos.pwr.edu.pl/developers/api/services/facperms/#select>`__","","administrator, beta"

fileshare
---------

.. csv-table::
   :header: Method, Function, Notes
   :widths: 35 45 20

   "`create_link <https://apps.usos.pwr.edu.pl/developers/api/services/fileshare/#create_link>`__","","administrator"
   "`parse_link <https://apps.usos.pwr.edu.pl/developers/api/services/fileshare/#parse_link>`__","``file_service.parse_link``",""
   "`set_404 <https://apps.usos.pwr.edu.pl/developers/api/services/fileshare/#set_404>`__","","administrator"

geo
---

.. csv-table::
   :header: Method, Function, Notes
   :widths: 35 45 20

   "`building <https://apps.usos.pwr.edu.pl/developers/api/services/geo/#building>`__","","deprecated"
   "`building2 <https://apps.usos.pwr.edu.pl/developers/api/services/geo/#building2>`__","``building_service.get_building``",""
   "`building_index <https://apps.usos.pwr.edu.pl/developers/api/services/geo/#building_index>`__","``building_service.get_buildings_index``",""
   "`buildings <https://apps.usos.pwr.edu.pl/developers/api/services/geo/#buildings>`__","","deprecated"
   "`buildings2 <https://apps.usos.pwr.edu.pl/developers/api/services/geo/#buildings2>`__","``building_service.get_buildings``",""
   "`room <https://apps.usos.pwr.edu.pl/developers/api/services/geo/#room>`__","``building_service.get_room``",""
   "`rooms <https://apps.usos.pwr.edu.pl/developers/api/services/geo/#rooms>`__","``building_service.get_rooms``",""
   "`staticmap <https://apps.usos.pwr.edu.pl/developers/api/services/geo/#staticmap>`__","","administrator, beta"

grades
------

.. csv-table::
   :header: Method, Function, Notes
   :widths: 35 45 20

   "`course_edition <https://apps.usos.pwr.edu.pl/developers/api/services/grades/#course_edition>`__","","deprecated"
   "`course_edition2 <https://apps.usos.pwr.edu.pl/developers/api/services/grades/#course_edition2>`__","``grade_service.get_course_edition_grades``",""
   "`exam <https://apps.usos.pwr.edu.pl/developers/api/services/grades/#exam>`__","``grade_service.get_exam_grades``",""
   "`grade <https://apps.usos.pwr.edu.pl/developers/api/services/grades/#grade>`__","``grade_service.get_grade``",""
   "`grade_type <https://apps.usos.pwr.edu.pl/developers/api/services/grades/#grade_type>`__","``grade_service.get_grade_type``",""
   "`grade_type_index <https://apps.usos.pwr.edu.pl/developers/api/services/grades/#grade_type_index>`__","``grade_service.get_grade_types_index``",""
   "`grade_types <https://apps.usos.pwr.edu.pl/developers/api/services/grades/#grade_types>`__","``grade_service.get_grade_types``",""
   "`latest <https://apps.usos.pwr.edu.pl/developers/api/services/grades/#latest>`__","``grade_service.get_latest_grades``",""
   "`terms <https://apps.usos.pwr.edu.pl/developers/api/services/grades/#terms>`__","","deprecated"
   "`terms2 <https://apps.usos.pwr.edu.pl/developers/api/services/grades/#terms2>`__","``grade_service.get_grades_by_terms``",""
   "`update_grade <https://apps.usos.pwr.edu.pl/developers/api/services/grades/#update_grade>`__","","administrator, beta"

groups
------

.. csv-table::
   :header: Method, Function, Notes
   :widths: 35 45 20

   "`class_group <https://apps.usos.pwr.edu.pl/developers/api/services/groups/#class_group>`__","``group_service.get_class_group``",""
   "`common_groups <https://apps.usos.pwr.edu.pl/developers/api/services/groups/#common_groups>`__","``group_service.get_common_groups``","beta"
   "`group <https://apps.usos.pwr.edu.pl/developers/api/services/groups/#group>`__","``group_service.get_group_by_id``",""
   "`groups <https://apps.usos.pwr.edu.pl/developers/api/services/groups/#groups>`__","``group_service.get_groups_by_ids``",""
   "`is_lecturer <https://apps.usos.pwr.edu.pl/developers/api/services/groups/#is_lecturer>`__","``group_service.is_lecturer``",""
   "`is_participant <https://apps.usos.pwr.edu.pl/developers/api/services/groups/#is_participant>`__","``group_service.is_participant``",""
   "`lecturer <https://apps.usos.pwr.edu.pl/developers/api/services/groups/#lecturer>`__","``group_service.get_groups_for_lecturer``",""
   "`participant <https://apps.usos.pwr.edu.pl/developers/api/services/groups/#participant>`__","``group_service.get_groups_for_participant``",""
   "`user <https://apps.usos.pwr.edu.pl/developers/api/services/groups/#user>`__","``group_service.get_groups_for_user``",""

guide
-----

.. csv-table::
   :header: Method, Function, Notes
   :widths: 35 45 20

   "`chapter <https://apps.usos.pwr.edu.pl/developers/api/services/guide/#chapter>`__","``guide_service.get_chapter``","beta"
   "`chapters <https://apps.usos.pwr.edu.pl/developers/api/services/guide/#chapters>`__","``guide_service.get_chapters``","beta"
   "`entries <https://apps.usos.pwr.edu.pl/developers/api/services/guide/#entries>`__","``guide_service.get_entries``","beta"
   "`entry <https://apps.usos.pwr.edu.pl/developers/api/services/guide/#entry>`__","``guide_service.get_entry``","beta"
   "`guide <https://apps.usos.pwr.edu.pl/developers/api/services/guide/#guide>`__","``guide_service.get_guide``","beta"
   "`page <https://apps.usos.pwr.edu.pl/developers/api/services/guide/#page>`__","``guide_service.get_page``","beta"
   "`pages <https://apps.usos.pwr.edu.pl/developers/api/services/guide/#pages>`__","``guide_service.get_pages``","beta"

housing
-------

.. csv-table::
   :header: Method, Function, Notes
   :widths: 35 45 20

   "`allocation_period <https://apps.usos.pwr.edu.pl/developers/api/services/housing/#allocation_period>`__","``housing_service.get_allocation_period``","beta"
   "`allocation_period_index <https://apps.usos.pwr.edu.pl/developers/api/services/housing/#allocation_period_index>`__","``housing_service.get_allocation_periods_index``","beta"
   "`allocation_periods <https://apps.usos.pwr.edu.pl/developers/api/services/housing/#allocation_periods>`__","``housing_service.get_allocation_periods``","beta"
   "`assignment <https://apps.usos.pwr.edu.pl/developers/api/services/housing/#assignment>`__","``housing_service.get_assignment``","beta"
   "`assignment_extend <https://apps.usos.pwr.edu.pl/developers/api/services/housing/#assignment_extend>`__","``housing_service.extend_assignment``","beta"
   "`assignments <https://apps.usos.pwr.edu.pl/developers/api/services/housing/#assignments>`__","``housing_service.get_assignments``","beta"
   "`check_in <https://apps.usos.pwr.edu.pl/developers/api/services/housing/#check_in>`__","``housing_service.check_in``","beta"
   "`check_out <https://apps.usos.pwr.edu.pl/developers/api/services/housing/#check_out>`__","``housing_service.check_out``","beta"
   "`dormitories <https://apps.usos.pwr.edu.pl/developers/api/services/housing/#dormitories>`__","``housing_service.get_dormitories``","beta"
   "`dormitory <https://apps.usos.pwr.edu.pl/developers/api/services/housing/#dormitory>`__","``housing_service.get_dormitory``","beta"
   "`dormitory_index <https://apps.usos.pwr.edu.pl/developers/api/services/housing/#dormitory_index>`__","``housing_service.get_dormitories_index``","beta"
   "`dormitory_user <https://apps.usos.pwr.edu.pl/developers/api/services/housing/#dormitory_user>`__","``housing_service.get_user``","beta"
   "`dormitory_users <https://apps.usos.pwr.edu.pl/developers/api/services/housing/#dormitory_users>`__","``housing_service.get_users``","beta"
   "`dormroom <https://apps.usos.pwr.edu.pl/developers/api/services/housing/#dormroom>`__","``housing_service.get_room``","beta"
   "`dormroom_type <https://apps.usos.pwr.edu.pl/developers/api/services/housing/#dormroom_type>`__","``housing_service.get_room_type``","beta"
   "`dormroom_type_index <https://apps.usos.pwr.edu.pl/developers/api/services/housing/#dormroom_type_index>`__","``housing_service.get_room_types_index``","beta"
   "`dormroom_types <https://apps.usos.pwr.edu.pl/developers/api/services/housing/#dormroom_types>`__","``housing_service.get_room_types``","beta"
   "`dormrooms <https://apps.usos.pwr.edu.pl/developers/api/services/housing/#dormrooms>`__","``housing_service.get_rooms``","beta"
   "`residence <https://apps.usos.pwr.edu.pl/developers/api/services/housing/#residence>`__","``housing_service.get_residence``","beta"
   "`residences <https://apps.usos.pwr.edu.pl/developers/api/services/housing/#residences>`__","``housing_service.get_residences``","beta"
   "`resident_type <https://apps.usos.pwr.edu.pl/developers/api/services/housing/#resident_type>`__","``housing_service.get_resident_type``","beta"
   "`resident_type_index <https://apps.usos.pwr.edu.pl/developers/api/services/housing/#resident_type_index>`__","``housing_service.get_resident_types_index``","beta"
   "`resident_types <https://apps.usos.pwr.edu.pl/developers/api/services/housing/#resident_types>`__","``housing_service.get_resident_types``","beta"
   "`unused_assignment_ids <https://apps.usos.pwr.edu.pl/developers/api/services/housing/#unused_assignment_ids>`__","``housing_service.get_unused_assignment_ids``","beta"

instaddr
--------

.. csv-table::
   :header: Method, Function, Notes
   :widths: 35 45 20

   "`all <https://apps.usos.pwr.edu.pl/developers/api/services/instaddr/#all>`__","","administrator, beta"
   "`create <https://apps.usos.pwr.edu.pl/developers/api/services/instaddr/#create>`__","","administrator, beta"
   "`delete <https://apps.usos.pwr.edu.pl/developers/api/services/instaddr/#delete>`__","","administrator, beta"
   "`inst_address <https://apps.usos.pwr.edu.pl/developers/api/services/instaddr/#inst_address>`__","``mail_service.get_institutional_address``","beta"
   "`inst_addresses <https://apps.usos.pwr.edu.pl/developers/api/services/instaddr/#inst_addresses>`__","","administrator, beta"
   "`update <https://apps.usos.pwr.edu.pl/developers/api/services/instaddr/#update>`__","","administrator, beta"
   "`update_user <https://apps.usos.pwr.edu.pl/developers/api/services/instaddr/#update_user>`__","","administrator, beta"
   "`user <https://apps.usos.pwr.edu.pl/developers/api/services/instaddr/#user>`__","","administrator, beta"

internships
-----------

.. csv-table::
   :header: Method, Function, Notes
   :widths: 35 45 20

   "`create_company <https://apps.usos.pwr.edu.pl/developers/api/services/internships/#create_company>`__","","administrator, beta"
   "`update_company <https://apps.usos.pwr.edu.pl/developers/api/services/internships/#update_company>`__","","administrator, beta"

mailclient
----------

.. csv-table::
   :header: Method, Function, Notes
   :widths: 35 45 20

   "`attachment <https://apps.usos.pwr.edu.pl/developers/api/services/mailclient/#attachment>`__","``mail_service.get_attachment``",""
   "`attachments <https://apps.usos.pwr.edu.pl/developers/api/services/mailclient/#attachments>`__","``mail_service.get_attachments``",""
   "`case_category <https://apps.usos.pwr.edu.pl/developers/api/services/mailclient/#case_category>`__","``mail_service.get_case_category``",""
   "`cases_categories <https://apps.usos.pwr.edu.pl/developers/api/services/mailclient/#cases_categories>`__","``mail_service.get_case_addresses``",""
   "`copy_message <https://apps.usos.pwr.edu.pl/developers/api/services/mailclient/#copy_message>`__","``mail_service.copy_message``",""
   "`create_and_send_message <https://apps.usos.pwr.edu.pl/developers/api/services/mailclient/#create_and_send_message>`__","``mail_service.create_and_send_message``",""
   "`create_message <https://apps.usos.pwr.edu.pl/developers/api/services/mailclient/#create_message>`__","``mail_service.create_message``",""
   "`delete_attachments <https://apps.usos.pwr.edu.pl/developers/api/services/mailclient/#delete_attachments>`__","``mail_service.delete_attachments``",""
   "`delete_messages <https://apps.usos.pwr.edu.pl/developers/api/services/mailclient/#delete_messages>`__","``mail_service.delete_messages``",""
   "`message <https://apps.usos.pwr.edu.pl/developers/api/services/mailclient/#message>`__","``mail_service.get_message``",""
   "`message_address_limit <https://apps.usos.pwr.edu.pl/developers/api/services/mailclient/#message_address_limit>`__","``mail_service.get_recipients_limit``",""
   "`messages <https://apps.usos.pwr.edu.pl/developers/api/services/mailclient/#messages>`__","``mail_service.get_messages``",""
   "`put_attachment <https://apps.usos.pwr.edu.pl/developers/api/services/mailclient/#put_attachment>`__","``mail_service.add_attachment``",""
   "`recipients <https://apps.usos.pwr.edu.pl/developers/api/services/mailclient/#recipients>`__","``mail_service.get_recipients``",""
   "`recipients_group <https://apps.usos.pwr.edu.pl/developers/api/services/mailclient/#recipients_group>`__","``mail_service.get_recipients_group``",""
   "`refresh_recipients <https://apps.usos.pwr.edu.pl/developers/api/services/mailclient/#refresh_recipients>`__","``mail_service.refresh_recipients``",""
   "`retry_send_message <https://apps.usos.pwr.edu.pl/developers/api/services/mailclient/#retry_send_message>`__","``mail_service.retry_send_message``",""
   "`send_message <https://apps.usos.pwr.edu.pl/developers/api/services/mailclient/#send_message>`__","``mail_service.send_message``",""
   "`update_attachment <https://apps.usos.pwr.edu.pl/developers/api/services/mailclient/#update_attachment>`__","``mail_service.update_attachment``",""
   "`update_message <https://apps.usos.pwr.edu.pl/developers/api/services/mailclient/#update_message>`__","``mail_service.update_message``",""
   "`update_recipients_group <https://apps.usos.pwr.edu.pl/developers/api/services/mailclient/#update_recipients_group>`__","``mail_service.update_recipients_group``",""
   "`user <https://apps.usos.pwr.edu.pl/developers/api/services/mailclient/#user>`__","``mail_service.get_user_messages``",""

mailing
-------

.. csv-table::
   :header: Method, Function, Notes
   :widths: 35 45 20

   "`check_message_status <https://apps.usos.pwr.edu.pl/developers/api/services/mailing/#check_message_status>`__","","administrator"
   "`check_messages_status <https://apps.usos.pwr.edu.pl/developers/api/services/mailing/#check_messages_status>`__","","administrator"
   "`send_simple_by_template <https://apps.usos.pwr.edu.pl/developers/api/services/mailing/#send_simple_by_template>`__","","administrator"
   "`send_simple_message <https://apps.usos.pwr.edu.pl/developers/api/services/mailing/#send_simple_message>`__","","administrator"
   "`send_simple_messages <https://apps.usos.pwr.edu.pl/developers/api/services/mailing/#send_simple_messages>`__","","administrator"
   "`system_status <https://apps.usos.pwr.edu.pl/developers/api/services/mailing/#system_status>`__","``mail_service.get_mailing_status``",""

meetings
--------

.. csv-table::
   :header: Method, Function, Notes
   :widths: 35 45 20

   "`accept_participant <https://apps.usos.pwr.edu.pl/developers/api/services/meetings/#accept_participant>`__","``meeting_service.accept_participant``",""
   "`available_meetings <https://apps.usos.pwr.edu.pl/developers/api/services/meetings/#available_meetings>`__","``meeting_service.get_available_meetings``",""
   "`cart <https://apps.usos.pwr.edu.pl/developers/api/services/meetings/#cart>`__","``meeting_service.get_user_sign_ups``",""
   "`course_meetings <https://apps.usos.pwr.edu.pl/developers/api/services/meetings/#course_meetings>`__","``meeting_service.get_course_meetings``",""
   "`courses_with_meetings <https://apps.usos.pwr.edu.pl/developers/api/services/meetings/#courses_with_meetings>`__","``meeting_service.get_course_units_with_meetings``",""
   "`delete_note <https://apps.usos.pwr.edu.pl/developers/api/services/meetings/#delete_note>`__","``meeting_service.delete_note``",""
   "`generate_meeting_dates <https://apps.usos.pwr.edu.pl/developers/api/services/meetings/#generate_meeting_dates>`__","``meeting_service.generate_dates``",""
   "`get_meeting_substantiations <https://apps.usos.pwr.edu.pl/developers/api/services/meetings/#get_meeting_substantiations>`__","``meeting_service.get_meeting_reasons``",""
   "`get_note <https://apps.usos.pwr.edu.pl/developers/api/services/meetings/#get_note>`__","``meeting_service.find_note``",""
   "`get_rejection_substantiations <https://apps.usos.pwr.edu.pl/developers/api/services/meetings/#get_rejection_substantiations>`__","``meeting_service.get_rejection_reasons``",""
   "`lecturer <https://apps.usos.pwr.edu.pl/developers/api/services/meetings/#lecturer>`__","``meeting_service.get_lecturer_meetings``",""
   "`lecturer_meeting_dates <https://apps.usos.pwr.edu.pl/developers/api/services/meetings/#lecturer_meeting_dates>`__","``meeting_service.get_dates_of_own_meeting``",""
   "`meeting <https://apps.usos.pwr.edu.pl/developers/api/services/meetings/#meeting>`__","``meeting_service.get_meeting``",""
   "`meeting_all_dates <https://apps.usos.pwr.edu.pl/developers/api/services/meetings/#meeting_all_dates>`__","``meeting_service.get_all_meeting_dates``",""
   "`meeting_date <https://apps.usos.pwr.edu.pl/developers/api/services/meetings/#meeting_date>`__","``meeting_service.get_meeting_date``",""
   "`meeting_date_participants <https://apps.usos.pwr.edu.pl/developers/api/services/meetings/#meeting_date_participants>`__","``meeting_service.get_participants``",""
   "`meeting_dates <https://apps.usos.pwr.edu.pl/developers/api/services/meetings/#meeting_dates>`__","``meeting_service.get_meeting_dates_by_ids``",""
   "`meetings <https://apps.usos.pwr.edu.pl/developers/api/services/meetings/#meetings>`__","``meeting_service.get_meetings``",""
   "`note <https://apps.usos.pwr.edu.pl/developers/api/services/meetings/#note>`__","``meeting_service.get_note``",""
   "`open_meeting_dates <https://apps.usos.pwr.edu.pl/developers/api/services/meetings/#open_meeting_dates>`__","``meeting_service.get_open_dates_of_lecturer``",""
   "`participant <https://apps.usos.pwr.edu.pl/developers/api/services/meetings/#participant>`__","``meeting_service.get_participant``",""
   "`participants <https://apps.usos.pwr.edu.pl/developers/api/services/meetings/#participants>`__","``meeting_service.get_participants_by_ids``",""
   "`put_note <https://apps.usos.pwr.edu.pl/developers/api/services/meetings/#put_note>`__","``meeting_service.save_note``",""
   "`reject_participant <https://apps.usos.pwr.edu.pl/developers/api/services/meetings/#reject_participant>`__","``meeting_service.reject_participant``",""
   "`search_meeting_dates <https://apps.usos.pwr.edu.pl/developers/api/services/meetings/#search_meeting_dates>`__","``meeting_service.get_meeting_dates``",""
   "`sign_off <https://apps.usos.pwr.edu.pl/developers/api/services/meetings/#sign_off>`__","``meeting_service.sign_off``",""
   "`sign_up <https://apps.usos.pwr.edu.pl/developers/api/services/meetings/#sign_up>`__","``meeting_service.sign_up``",""
   "`sign_up_non_usos_person <https://apps.usos.pwr.edu.pl/developers/api/services/meetings/#sign_up_non_usos_person>`__","``meeting_service.sign_up_external_person``",""
   "`sign_up_specific_user <https://apps.usos.pwr.edu.pl/developers/api/services/meetings/#sign_up_specific_user>`__","``meeting_service.sign_up_user``",""
   "`substantiation <https://apps.usos.pwr.edu.pl/developers/api/services/meetings/#substantiation>`__","``meeting_service.get_reason``",""
   "`user_calendar <https://apps.usos.pwr.edu.pl/developers/api/services/meetings/#user_calendar>`__","``meeting_service.get_dates_of_lecturer``",""

mobility
--------

.. csv-table::
   :header: Method, Function, Notes
   :widths: 35 45 20

   "`approval <https://apps.usos.pwr.edu.pl/developers/api/services/mobility/#approval>`__","``mobility_service.get_approval``",""
   "`approve <https://apps.usos.pwr.edu.pl/developers/api/services/mobility/#approve>`__","``mobility_service.approve_version``",""
   "`cancel_approvals <https://apps.usos.pwr.edu.pl/developers/api/services/mobility/#cancel_approvals>`__","``mobility_service.cancel_approvals``",""
   "`cancel_version <https://apps.usos.pwr.edu.pl/developers/api/services/mobility/#cancel_version>`__","``mobility_service.cancel_version``",""
   "`change_reason <https://apps.usos.pwr.edu.pl/developers/api/services/mobility/#change_reason>`__","``mobility_service.get_change_reason``",""
   "`change_reasons <https://apps.usos.pwr.edu.pl/developers/api/services/mobility/#change_reasons>`__","``mobility_service.get_change_reasons``",""
   "`component <https://apps.usos.pwr.edu.pl/developers/api/services/mobility/#component>`__","``mobility_service.get_component``",""
   "`coordinator <https://apps.usos.pwr.edu.pl/developers/api/services/mobility/#coordinator>`__","``mobility_service.get_coordinator_mobilities``",""
   "`create_cnr <https://apps.usos.pwr.edu.pl/developers/api/services/mobility/#create_cnr>`__","``mobility_service.send_change_notification``",""
   "`create_component <https://apps.usos.pwr.edu.pl/developers/api/services/mobility/#create_component>`__","``mobility_service.create_component``",""
   "`create_draft <https://apps.usos.pwr.edu.pl/developers/api/services/mobility/#create_draft>`__","``mobility_service.create_version``",""
   "`create_external_user <https://apps.usos.pwr.edu.pl/developers/api/services/mobility/#create_external_user>`__","``mobility_service.create_external_user``",""
   "`create_la <https://apps.usos.pwr.edu.pl/developers/api/services/mobility/#create_la>`__","``mobility_service.create_learning_agreement``",""
   "`decision <https://apps.usos.pwr.edu.pl/developers/api/services/mobility/#decision>`__","``mobility_service.get_decision``",""
   "`decision_points <https://apps.usos.pwr.edu.pl/developers/api/services/mobility/#decision_points>`__","``mobility_service.get_decision_points``",""
   "`decisions_course <https://apps.usos.pwr.edu.pl/developers/api/services/mobility/#decisions_course>`__","``mobility_service.get_decision_course``",""
   "`delete_component <https://apps.usos.pwr.edu.pl/developers/api/services/mobility/#delete_component>`__","``mobility_service.delete_component``",""
   "`delete_decisions_course <https://apps.usos.pwr.edu.pl/developers/api/services/mobility/#delete_decisions_course>`__","``mobility_service.delete_decision_course``",""
   "`delete_decisions_points <https://apps.usos.pwr.edu.pl/developers/api/services/mobility/#delete_decisions_points>`__","``mobility_service.delete_decision_points``",""
   "`delete_external_course <https://apps.usos.pwr.edu.pl/developers/api/services/mobility/#delete_external_course>`__","``mobility_service.delete_external_course``",""
   "`delete_external_unit <https://apps.usos.pwr.edu.pl/developers/api/services/mobility/#delete_external_unit>`__","``mobility_service.delete_external_course_unit``","44 / 45"
   "`delete_la <https://apps.usos.pwr.edu.pl/developers/api/services/mobility/#delete_la>`__","``mobility_service.delete_learning_agreement``",""
   "`delete_version <https://apps.usos.pwr.edu.pl/developers/api/services/mobility/#delete_version>`__","``mobility_service.delete_version``",""
   "`external_course <https://apps.usos.pwr.edu.pl/developers/api/services/mobility/#external_course>`__","``mobility_service.get_external_course``",""
   "`external_course_unit <https://apps.usos.pwr.edu.pl/developers/api/services/mobility/#external_course_unit>`__","``mobility_service.get_external_course_unit``","44 / 45"
   "`external_user <https://apps.usos.pwr.edu.pl/developers/api/services/mobility/#external_user>`__","``mobility_service.get_external_user``",""
   "`fetch_pdf <https://apps.usos.pwr.edu.pl/developers/api/services/mobility/#fetch_pdf>`__","``mobility_service.get_agreement_pdf``","beta, 40 / 45"
   "`institution <https://apps.usos.pwr.edu.pl/developers/api/services/mobility/#institution>`__","``mobility_service.get_institution``",""
   "`la <https://apps.usos.pwr.edu.pl/developers/api/services/mobility/#la>`__","``mobility_service.get_learning_agreement``",""
   "`la_to_decision <https://apps.usos.pwr.edu.pl/developers/api/services/mobility/#la_to_decision>`__","``mobility_service.link_decision``",""
   "`la_version <https://apps.usos.pwr.edu.pl/developers/api/services/mobility/#la_version>`__","``mobility_service.get_version``",""
   "`language <https://apps.usos.pwr.edu.pl/developers/api/services/mobility/#language>`__","``mobility_service.get_language``","44 / 45"
   "`languages_index <https://apps.usos.pwr.edu.pl/developers/api/services/mobility/#languages_index>`__","``mobility_service.get_languages_index``","44 / 45"
   "`mobility <https://apps.usos.pwr.edu.pl/developers/api/services/mobility/#mobility>`__","``mobility_service.get_mobility``",""
   "`points_type <https://apps.usos.pwr.edu.pl/developers/api/services/mobility/#points_type>`__","``mobility_service.get_points_type``",""
   "`points_type_index <https://apps.usos.pwr.edu.pl/developers/api/services/mobility/#points_type_index>`__","``mobility_service.get_points_types_index``",""
   "`search_course <https://apps.usos.pwr.edu.pl/developers/api/services/mobility/#search_course>`__","``mobility_service.search_courses``",""
   "`student <https://apps.usos.pwr.edu.pl/developers/api/services/mobility/#student>`__","``mobility_service.get_student_mobilities``",""
   "`update_component <https://apps.usos.pwr.edu.pl/developers/api/services/mobility/#update_component>`__","``mobility_service.update_component``",""
   "`update_decision <https://apps.usos.pwr.edu.pl/developers/api/services/mobility/#update_decision>`__","``mobility_service.update_decision``",""
   "`update_decision_course <https://apps.usos.pwr.edu.pl/developers/api/services/mobility/#update_decision_course>`__","``mobility_service.update_decision_course``",""
   "`update_decision_points <https://apps.usos.pwr.edu.pl/developers/api/services/mobility/#update_decision_points>`__","``mobility_service.update_decision_points``",""
   "`update_external_course <https://apps.usos.pwr.edu.pl/developers/api/services/mobility/#update_external_course>`__","``mobility_service.update_external_course``",""
   "`update_external_unit <https://apps.usos.pwr.edu.pl/developers/api/services/mobility/#update_external_unit>`__","``mobility_service.update_external_course_unit``","44 / 45"
   "`update_external_user <https://apps.usos.pwr.edu.pl/developers/api/services/mobility/#update_external_user>`__","``mobility_service.update_external_user``",""
   "`update_la <https://apps.usos.pwr.edu.pl/developers/api/services/mobility/#update_la>`__","``mobility_service.update_learning_agreement``",""
   "`update_la_status <https://apps.usos.pwr.edu.pl/developers/api/services/mobility/#update_la_status>`__","``mobility_service.update_learning_agreement_status``",""
   "`update_mobility <https://apps.usos.pwr.edu.pl/developers/api/services/mobility/#update_mobility>`__","``mobility_service.update_mobility``",""
   "`update_status <https://apps.usos.pwr.edu.pl/developers/api/services/mobility/#update_status>`__","","administrator"

news
----

.. csv-table::
   :header: Method, Function, Notes
   :widths: 35 45 20

   "`article <https://apps.usos.pwr.edu.pl/developers/api/services/news/#article>`__","``news_service.get_article``","beta"
   "`articles <https://apps.usos.pwr.edu.pl/developers/api/services/news/#articles>`__","``news_service.get_articles``","beta"
   "`category_index <https://apps.usos.pwr.edu.pl/developers/api/services/news/#category_index>`__","``news_service.get_categories_index``","beta"
   "`search <https://apps.usos.pwr.edu.pl/developers/api/services/news/#search>`__","``news_service.search_articles``","beta"

oauth
-----

.. csv-table::
   :header: Method, Function, Notes
   :widths: 35 45 20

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
   :widths: 35 45 20

   "`impersonated_token <https://apps.usos.pwr.edu.pl/developers/api/services/oauth2/#impersonated_token>`__","","administrator, beta"

payments
--------

.. csv-table::
   :header: Method, Function, Notes
   :widths: 35 45 20

   "`choose_installment_plan <https://apps.usos.pwr.edu.pl/developers/api/services/payments/#choose_installment_plan>`__","``payment_service.choose_installment_plan``",""
   "`installment <https://apps.usos.pwr.edu.pl/developers/api/services/payments/#installment>`__","``payment_service.get_installment``",""
   "`installment_plan <https://apps.usos.pwr.edu.pl/developers/api/services/payments/#installment_plan>`__","``payment_service.get_installment_plan``",""
   "`payment <https://apps.usos.pwr.edu.pl/developers/api/services/payments/#payment>`__","``payment_service.get_payment``",""
   "`remittance <https://apps.usos.pwr.edu.pl/developers/api/services/payments/#remittance>`__","``payment_service.get_remittance``",""
   "`user_accounts <https://apps.usos.pwr.edu.pl/developers/api/services/payments/#user_accounts>`__","``payment_service.get_user_accounts``",""
   "`user_payments <https://apps.usos.pwr.edu.pl/developers/api/services/payments/#user_payments>`__","``payment_service.get_user_payments``",""
   "`user_remittances <https://apps.usos.pwr.edu.pl/developers/api/services/payments/#user_remittances>`__","``payment_service.get_user_remittances``",""

phones
------

.. csv-table::
   :header: Method, Function, Notes
   :widths: 35 45 20

   "`phone_number <https://apps.usos.pwr.edu.pl/developers/api/services/phones/#phone_number>`__","``building_service.get_phone_number``","beta"
   "`phone_type <https://apps.usos.pwr.edu.pl/developers/api/services/phones/#phone_type>`__","``building_service.get_phone_type``","beta"
   "`replace <https://apps.usos.pwr.edu.pl/developers/api/services/phones/#replace>`__","","administrator, beta"
   "`select <https://apps.usos.pwr.edu.pl/developers/api/services/phones/#select>`__","","administrator, beta"

photos
------

.. csv-table::
   :header: Method, Function, Notes
   :widths: 35 45 20

   "`can_see_photo <https://apps.usos.pwr.edu.pl/developers/api/services/photos/#can_see_photo>`__","``user_service.can_see_photo``","beta"
   "`delete_photo <https://apps.usos.pwr.edu.pl/developers/api/services/photos/#delete_photo>`__","","administrator, beta"
   "`my_photo_visibility <https://apps.usos.pwr.edu.pl/developers/api/services/photos/#my_photo_visibility>`__","``user_service.get_photo_visibility``",""
   "`photo <https://apps.usos.pwr.edu.pl/developers/api/services/photos/#photo>`__","``user_service.get_photo``","beta"
   "`settings <https://apps.usos.pwr.edu.pl/developers/api/services/photos/#settings>`__","","administrator, beta"
   "`update_photo <https://apps.usos.pwr.edu.pl/developers/api/services/photos/#update_photo>`__","","administrator, beta"

pit
---

.. csv-table::
   :header: Method, Function, Notes
   :widths: 35 45 20

   "`fetch_pdf <https://apps.usos.pwr.edu.pl/developers/api/services/pit/#fetch_pdf>`__","","administrator, beta"
   "`pit <https://apps.usos.pwr.edu.pl/developers/api/services/pit/#pit>`__","","administrator, beta"
   "`user <https://apps.usos.pwr.edu.pl/developers/api/services/pit/#user>`__","","administrator, beta"

plctests
--------

.. csv-table::
   :header: Method, Function, Notes
   :widths: 35 45 20

   "`test <https://apps.usos.pwr.edu.pl/developers/api/services/plctests/#test>`__","``placement_test_service.get_test``","beta"
   "`test_result <https://apps.usos.pwr.edu.pl/developers/api/services/plctests/#test_result>`__","``placement_test_service.get_result``","beta"
   "`tests_index <https://apps.usos.pwr.edu.pl/developers/api/services/plctests/#tests_index>`__","``placement_test_service.get_test_ids``","beta"
   "`update_result <https://apps.usos.pwr.edu.pl/developers/api/services/plctests/#update_result>`__","","administrator, beta"
   "`update_results <https://apps.usos.pwr.edu.pl/developers/api/services/plctests/#update_results>`__","","administrator, beta"
   "`user <https://apps.usos.pwr.edu.pl/developers/api/services/plctests/#user>`__","``placement_test_service.get_results``","beta"

prgroups
--------

.. csv-table::
   :header: Method, Function, Notes
   :widths: 35 45 20

   "`admin <https://apps.usos.pwr.edu.pl/developers/api/services/prgroups/#admin>`__","``user_group_service.get_administered_primary_groups``","beta"
   "`auto_assign_users <https://apps.usos.pwr.edu.pl/developers/api/services/prgroups/#auto_assign_users>`__","","administrator, beta"
   "`create_descriptor <https://apps.usos.pwr.edu.pl/developers/api/services/prgroups/#create_descriptor>`__","","administrator, beta"
   "`delete_descriptors <https://apps.usos.pwr.edu.pl/developers/api/services/prgroups/#delete_descriptors>`__","","administrator, beta"
   "`descriptor <https://apps.usos.pwr.edu.pl/developers/api/services/prgroups/#descriptor>`__","","administrator, beta"
   "`descriptors <https://apps.usos.pwr.edu.pl/developers/api/services/prgroups/#descriptors>`__","","administrator, beta"
   "`descriptors_all <https://apps.usos.pwr.edu.pl/developers/api/services/prgroups/#descriptors_all>`__","","administrator, beta"
   "`primary_group <https://apps.usos.pwr.edu.pl/developers/api/services/prgroups/#primary_group>`__","``user_group_service.get_primary_group``","beta"
   "`primary_groups <https://apps.usos.pwr.edu.pl/developers/api/services/prgroups/#primary_groups>`__","``user_group_service.get_primary_groups``","beta"
   "`schema <https://apps.usos.pwr.edu.pl/developers/api/services/prgroups/#schema>`__","","administrator, beta"
   "`update_descriptor <https://apps.usos.pwr.edu.pl/developers/api/services/prgroups/#update_descriptor>`__","","administrator, beta"
   "`update_user <https://apps.usos.pwr.edu.pl/developers/api/services/prgroups/#update_user>`__","","administrator, beta"
   "`user <https://apps.usos.pwr.edu.pl/developers/api/services/prgroups/#user>`__","``user_group_service.get_primary_groups_of_user``","beta"

progs
-----

.. csv-table::
   :header: Method, Function, Notes
   :widths: 35 45 20

   "`programme <https://apps.usos.pwr.edu.pl/developers/api/services/progs/#programme>`__","``programme_service.get_programme``",""
   "`programmes <https://apps.usos.pwr.edu.pl/developers/api/services/progs/#programmes>`__","``programme_service.get_programmes``",""
   "`search <https://apps.usos.pwr.edu.pl/developers/api/services/progs/#search>`__","``programme_service.search_programmes``",""
   "`search_history_affect <https://apps.usos.pwr.edu.pl/developers/api/services/progs/#search_history_affect>`__","``programme_service.add_to_search_history``",""
   "`stage <https://apps.usos.pwr.edu.pl/developers/api/services/progs/#stage>`__","``programme_service.get_stage``",""
   "`student <https://apps.usos.pwr.edu.pl/developers/api/services/progs/#student>`__","``programme_service.get_student_programmes``",""
   "`student_programme <https://apps.usos.pwr.edu.pl/developers/api/services/progs/#student_programme>`__","``programme_service.get_student_programme``",""
   "`student_programmes <https://apps.usos.pwr.edu.pl/developers/api/services/progs/#student_programmes>`__","``programme_service.get_student_programmes_by_ids``",""

pwr_diploma
-----------

.. csv-table::
   :header: Method, Function, Notes
   :widths: 35 45 20

   "`student_data_test <https://apps.usos.pwr.edu.pl/developers/api/services/pwr_diploma/#student_data_test>`__","","administrator, 1 / 45"

registrations
-------------

.. csv-table::
   :header: Method, Function, Notes
   :widths: 35 45 20

   "`course_registration_rounds <https://apps.usos.pwr.edu.pl/developers/api/services/registrations/#course_registration_rounds>`__","``registration_service.get_registration_rounds``",""
   "`courses_cart <https://apps.usos.pwr.edu.pl/developers/api/services/registrations/#courses_cart>`__","``registration_service.get_courses_cart``",""
   "`faculty_registrations <https://apps.usos.pwr.edu.pl/developers/api/services/registrations/#faculty_registrations>`__","``registration_service.get_faculty_registrations``",""
   "`faculty_token_registrations <https://apps.usos.pwr.edu.pl/developers/api/services/registrations/#faculty_token_registrations>`__","``registration_service.get_faculty_token_registrations``",""
   "`ranking <https://apps.usos.pwr.edu.pl/developers/api/services/registrations/#ranking>`__","``registration_service.get_ranking``",""
   "`register <https://apps.usos.pwr.edu.pl/developers/api/services/registrations/#register>`__","``registration_service.register_to_course``",""
   "`registration <https://apps.usos.pwr.edu.pl/developers/api/services/registrations/#registration>`__","``registration_service.get_registration``",""
   "`registration_course <https://apps.usos.pwr.edu.pl/developers/api/services/registrations/#registration_course>`__","``registration_service.get_registration_course``",""
   "`registration_round <https://apps.usos.pwr.edu.pl/developers/api/services/registrations/#registration_round>`__","``registration_service.get_registration_round``",""
   "`registration_round_courses <https://apps.usos.pwr.edu.pl/developers/api/services/registrations/#registration_round_courses>`__","``registration_service.get_round_courses``",""
   "`search_rounds <https://apps.usos.pwr.edu.pl/developers/api/services/registrations/#search_rounds>`__","``registration_service.search_rounds``",""
   "`search_token_rounds <https://apps.usos.pwr.edu.pl/developers/api/services/registrations/#search_token_rounds>`__","``registration_service.search_token_rounds``",""
   "`token_registration <https://apps.usos.pwr.edu.pl/developers/api/services/registrations/#token_registration>`__","``registration_service.get_token_registration``",""
   "`token_registration_course <https://apps.usos.pwr.edu.pl/developers/api/services/registrations/#token_registration_course>`__","``registration_service.get_token_registration_course``",""
   "`token_registration_round <https://apps.usos.pwr.edu.pl/developers/api/services/registrations/#token_registration_round>`__","``registration_service.get_token_registration_round``",""
   "`unregister <https://apps.usos.pwr.edu.pl/developers/api/services/registrations/#unregister>`__","``registration_service.unregister_from_course``",""
   "`user_registrations <https://apps.usos.pwr.edu.pl/developers/api/services/registrations/#user_registrations>`__","``registration_service.get_user_registrations``",""
   "`user_token_registrations <https://apps.usos.pwr.edu.pl/developers/api/services/registrations/#user_token_registrations>`__","``registration_service.get_user_token_registrations``",""

slips
-----

.. csv-table::
   :header: Method, Function, Notes
   :widths: 35 45 20

   "`add_question <https://apps.usos.pwr.edu.pl/developers/api/services/slips/#add_question>`__","``slip_service.add_question``","beta"
   "`create_template <https://apps.usos.pwr.edu.pl/developers/api/services/slips/#create_template>`__","``slip_service.create_template``","beta"
   "`delete_question <https://apps.usos.pwr.edu.pl/developers/api/services/slips/#delete_question>`__","``slip_service.delete_question``","beta"
   "`delete_slip <https://apps.usos.pwr.edu.pl/developers/api/services/slips/#delete_slip>`__","``slip_service.delete_slip``","beta"
   "`delete_template <https://apps.usos.pwr.edu.pl/developers/api/services/slips/#delete_template>`__","``slip_service.delete_template``","beta"
   "`issue_slip <https://apps.usos.pwr.edu.pl/developers/api/services/slips/#issue_slip>`__","``slip_service.issue_slip``","beta"
   "`question <https://apps.usos.pwr.edu.pl/developers/api/services/slips/#question>`__","``slip_service.get_question``","beta"
   "`questions <https://apps.usos.pwr.edu.pl/developers/api/services/slips/#questions>`__","``slip_service.get_questions``","beta"
   "`search_answerer <https://apps.usos.pwr.edu.pl/developers/api/services/slips/#search_answerer>`__","``slip_service.search_answerers``","beta"
   "`search_issuer <https://apps.usos.pwr.edu.pl/developers/api/services/slips/#search_issuer>`__","``slip_service.search_issuers``","beta"
   "`search_slips <https://apps.usos.pwr.edu.pl/developers/api/services/slips/#search_slips>`__","``slip_service.search_slips``","beta"
   "`search_templates <https://apps.usos.pwr.edu.pl/developers/api/services/slips/#search_templates>`__","``slip_service.search_templates``","beta"
   "`slip <https://apps.usos.pwr.edu.pl/developers/api/services/slips/#slip>`__","``slip_service.get_slip``","beta"
   "`slipquestion <https://apps.usos.pwr.edu.pl/developers/api/services/slips/#slipquestion>`__","``slip_service.get_slip_item``","beta"
   "`slipquestions <https://apps.usos.pwr.edu.pl/developers/api/services/slips/#slipquestions>`__","``slip_service.get_slip_items``","beta"
   "`slips <https://apps.usos.pwr.edu.pl/developers/api/services/slips/#slips>`__","``slip_service.get_slips``","beta"
   "`template <https://apps.usos.pwr.edu.pl/developers/api/services/slips/#template>`__","``slip_service.get_template``","beta"
   "`templates <https://apps.usos.pwr.edu.pl/developers/api/services/slips/#templates>`__","``slip_service.get_templates``","beta"
   "`to_be_answered <https://apps.usos.pwr.edu.pl/developers/api/services/slips/#to_be_answered>`__","``slip_service.get_items_to_answer``","beta"
   "`trigger <https://apps.usos.pwr.edu.pl/developers/api/services/slips/#trigger>`__","``slip_service.get_trigger``","beta"
   "`trigger_index <https://apps.usos.pwr.edu.pl/developers/api/services/slips/#trigger_index>`__","``slip_service.get_triggers_index``","beta"
   "`triggers <https://apps.usos.pwr.edu.pl/developers/api/services/slips/#triggers>`__","``slip_service.get_triggers``","beta"
   "`update_question <https://apps.usos.pwr.edu.pl/developers/api/services/slips/#update_question>`__","``slip_service.update_question``","beta"
   "`update_slip <https://apps.usos.pwr.edu.pl/developers/api/services/slips/#update_slip>`__","``slip_service.update_slip``","beta"
   "`update_slipquestion <https://apps.usos.pwr.edu.pl/developers/api/services/slips/#update_slipquestion>`__","``slip_service.update_slip_item``","beta"
   "`update_template <https://apps.usos.pwr.edu.pl/developers/api/services/slips/#update_template>`__","``slip_service.update_template``","beta"
   "`user_roles <https://apps.usos.pwr.edu.pl/developers/api/services/slips/#user_roles>`__","``slip_service.get_user_roles``","beta"

statements
----------

.. csv-table::
   :header: Method, Function, Notes
   :widths: 35 45 20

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
   :widths: 35 45 20

   "`fill_out <https://apps.usos.pwr.edu.pl/developers/api/services/surveys/#fill_out>`__","","deprecated"
   "`fill_out2 <https://apps.usos.pwr.edu.pl/developers/api/services/surveys/#fill_out2>`__","``survey_service.fill_out_survey``","beta"
   "`survey <https://apps.usos.pwr.edu.pl/developers/api/services/surveys/#survey>`__","","deprecated"
   "`survey2 <https://apps.usos.pwr.edu.pl/developers/api/services/surveys/#survey2>`__","``survey_service.get_survey``","beta"
   "`surveys <https://apps.usos.pwr.edu.pl/developers/api/services/surveys/#surveys>`__","","deprecated"
   "`surveys2 <https://apps.usos.pwr.edu.pl/developers/api/services/surveys/#surveys2>`__","``survey_service.get_surveys``","beta"
   "`surveys_about_me <https://apps.usos.pwr.edu.pl/developers/api/services/surveys/#surveys_about_me>`__","","deprecated"
   "`surveys_about_me2 <https://apps.usos.pwr.edu.pl/developers/api/services/surveys/#surveys_about_me2>`__","``survey_service.get_surveys_about_me``","beta"
   "`surveys_to_fill <https://apps.usos.pwr.edu.pl/developers/api/services/surveys/#surveys_to_fill>`__","","deprecated"
   "`surveys_to_fill2 <https://apps.usos.pwr.edu.pl/developers/api/services/surveys/#surveys_to_fill2>`__","``survey_service.get_surveys_to_fill``","beta"

terms
-----

.. csv-table::
   :header: Method, Function, Notes
   :widths: 35 45 20

   "`search <https://apps.usos.pwr.edu.pl/developers/api/services/terms/#search>`__","``term_service.search_terms``","beta"
   "`term <https://apps.usos.pwr.edu.pl/developers/api/services/terms/#term>`__","``term_service.get_term``",""
   "`terms <https://apps.usos.pwr.edu.pl/developers/api/services/terms/#terms>`__","``term_service.get_terms``",""
   "`terms_index <https://apps.usos.pwr.edu.pl/developers/api/services/terms/#terms_index>`__","``term_service.get_terms_index``",""

theses
------

.. csv-table::
   :header: Method, Function, Notes
   :widths: 35 45 20

   "`authorship_preference <https://apps.usos.pwr.edu.pl/developers/api/services/theses/#authorship_preference>`__","","administrator"
   "`exam_report <https://apps.usos.pwr.edu.pl/developers/api/services/theses/#exam_report>`__","``thesis_service.get_exam_report``","beta"
   "`exam_reports <https://apps.usos.pwr.edu.pl/developers/api/services/theses/#exam_reports>`__","``thesis_service.get_exam_reports``","beta"
   "`search <https://apps.usos.pwr.edu.pl/developers/api/services/theses/#search>`__","``thesis_service.search_theses``",""
   "`search_history_affect <https://apps.usos.pwr.edu.pl/developers/api/services/theses/#search_history_affect>`__","``thesis_service.add_to_search_history``",""
   "`sign_report <https://apps.usos.pwr.edu.pl/developers/api/services/theses/#sign_report>`__","``thesis_service.sign_exam_report``","beta"
   "`signable_reports <https://apps.usos.pwr.edu.pl/developers/api/services/theses/#signable_reports>`__","``thesis_service.get_signable_exam_reports``","beta"
   "`theses <https://apps.usos.pwr.edu.pl/developers/api/services/theses/#theses>`__","``thesis_service.get_theses``",""
   "`thesis <https://apps.usos.pwr.edu.pl/developers/api/services/theses/#thesis>`__","``thesis_service.get_thesis``",""
   "`user <https://apps.usos.pwr.edu.pl/developers/api/services/theses/#user>`__","``thesis_service.get_user_theses``",""
   "`users <https://apps.usos.pwr.edu.pl/developers/api/services/theses/#users>`__","``thesis_service.get_theses_of_users``",""

tt
--

.. csv-table::
   :header: Method, Function, Notes
   :widths: 35 45 20

   "`classgroup <https://apps.usos.pwr.edu.pl/developers/api/services/tt/#classgroup>`__","``timetable_service.get_group_timetable``",""
   "`classgroup_dates <https://apps.usos.pwr.edu.pl/developers/api/services/tt/#classgroup_dates>`__","``timetable_service.get_group_dates``",""
   "`classgroup_dates2 <https://apps.usos.pwr.edu.pl/developers/api/services/tt/#classgroup_dates2>`__","``timetable_service.get_all_group_activities``",""
   "`classgroups <https://apps.usos.pwr.edu.pl/developers/api/services/tt/#classgroups>`__","``timetable_service.get_groups_timetable``",""
   "`course_edition <https://apps.usos.pwr.edu.pl/developers/api/services/tt/#course_edition>`__","``timetable_service.get_course_edition_timetable``",""
   "`course_editions <https://apps.usos.pwr.edu.pl/developers/api/services/tt/#course_editions>`__","``timetable_service.get_course_editions_timetable``",""
   "`room <https://apps.usos.pwr.edu.pl/developers/api/services/tt/#room>`__","``timetable_service.get_room_timetable``",""
   "`staff <https://apps.usos.pwr.edu.pl/developers/api/services/tt/#staff>`__","``timetable_service.get_staff_timetable``",""
   "`student <https://apps.usos.pwr.edu.pl/developers/api/services/tt/#student>`__","``timetable_service.get_student_timetable``",""
   "`upcoming_ical <https://apps.usos.pwr.edu.pl/developers/api/services/tt/#upcoming_ical>`__","``timetable_service.get_calendar_file``",""
   "`upcoming_share <https://apps.usos.pwr.edu.pl/developers/api/services/tt/#upcoming_share>`__","``timetable_service.get_calendar_address``",""
   "`user <https://apps.usos.pwr.edu.pl/developers/api/services/tt/#user>`__","``timetable_service.get_user_timetable``",""

uprefs
------

.. csv-table::
   :header: Method, Function, Notes
   :widths: 35 45 20

   "`change_preference <https://apps.usos.pwr.edu.pl/developers/api/services/uprefs/#change_preference>`__","``preference_service.change_preference``",""
   "`preference <https://apps.usos.pwr.edu.pl/developers/api/services/uprefs/#preference>`__","``preference_service.get_preference``",""
   "`preferences <https://apps.usos.pwr.edu.pl/developers/api/services/uprefs/#preferences>`__","``preference_service.get_preferences``",""
   "`values <https://apps.usos.pwr.edu.pl/developers/api/services/uprefs/#values>`__","","administrator"

users
-----

.. csv-table::
   :header: Method, Function, Notes
   :widths: 35 45 20

   "`change <https://apps.usos.pwr.edu.pl/developers/api/services/users/#change>`__","``user_service.change_user``","beta"
   "`employment_functions <https://apps.usos.pwr.edu.pl/developers/api/services/users/#employment_functions>`__","``user_service.get_employment_functions``",""
   "`employment_group <https://apps.usos.pwr.edu.pl/developers/api/services/users/#employment_group>`__","``user_service.get_employment_group``",""
   "`employment_groups_index <https://apps.usos.pwr.edu.pl/developers/api/services/users/#employment_groups_index>`__","``user_service.get_employment_groups_index``",""
   "`employment_positions <https://apps.usos.pwr.edu.pl/developers/api/services/users/#employment_positions>`__","``user_service.get_employment_positions``",""
   "`pesel <https://apps.usos.pwr.edu.pl/developers/api/services/users/#pesel>`__","","administrator"
   "`photo <https://apps.usos.pwr.edu.pl/developers/api/services/users/#photo>`__","","deprecated"
   "`position <https://apps.usos.pwr.edu.pl/developers/api/services/users/#position>`__","``user_service.get_position``",""
   "`search <https://apps.usos.pwr.edu.pl/developers/api/services/users/#search>`__","","deprecated"
   "`search2 <https://apps.usos.pwr.edu.pl/developers/api/services/users/#search2>`__","``user_service.search_users``",""
   "`search_by_email <https://apps.usos.pwr.edu.pl/developers/api/services/users/#search_by_email>`__","","administrator"
   "`search_current_students <https://apps.usos.pwr.edu.pl/developers/api/services/users/#search_current_students>`__","","deprecated"
   "`search_current_teachers <https://apps.usos.pwr.edu.pl/developers/api/services/users/#search_current_teachers>`__","","deprecated"
   "`search_history_affect <https://apps.usos.pwr.edu.pl/developers/api/services/users/#search_history_affect>`__","``user_service.add_to_search_history``",""
   "`search_staff <https://apps.usos.pwr.edu.pl/developers/api/services/users/#search_staff>`__","","deprecated"
   "`search_students <https://apps.usos.pwr.edu.pl/developers/api/services/users/#search_students>`__","","deprecated"
   "`staff_index <https://apps.usos.pwr.edu.pl/developers/api/services/users/#staff_index>`__","``user_service.get_staff_index``",""
   "`student_index <https://apps.usos.pwr.edu.pl/developers/api/services/users/#student_index>`__","``user_service.get_student_index``",""
   "`student_programmes <https://apps.usos.pwr.edu.pl/developers/api/services/users/#student_programmes>`__","","deprecated"
   "`user <https://apps.usos.pwr.edu.pl/developers/api/services/users/#user>`__","``user_service.get_user``",""
   "`user2 <https://apps.usos.pwr.edu.pl/developers/api/services/users/#user2>`__","",""
   "`users <https://apps.usos.pwr.edu.pl/developers/api/services/users/#users>`__","``user_service.get_users``",""
