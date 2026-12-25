.. Written by scripts/reference.py coverage, do not edit.

Coverage
========

The reference of https://apps.usos.pwr.edu.pl/ (version 7.3.1.1-2, 2026-12-25) has 598 methods.
470 of them can be used by an ordinary application and are not deprecated.
46 of these have their own function. Every other method can be called with
:meth:`client.call() <usos_api.client.USOSClient.call>`.

Notes: *beta* methods may change; *administrator* methods need a consumer key with administrative rights;
*n* / 45 is the number of installations that have the method, given when some do not have it.

adm_documents
-------------

.. list-table::
   :widths: 35 45 20
   :header-rows: 1

   * - Method
     - Function
     - Notes
   * - `document <https://apps.usos.pwr.edu.pl/developers/api/services/adm_documents/#document>`__
     -
     -
   * - `generate_code <https://apps.usos.pwr.edu.pl/developers/api/services/adm_documents/#generate_code>`__
     -
     -
   * - `get_upd <https://apps.usos.pwr.edu.pl/developers/api/services/adm_documents/#get_upd>`__
     -
     -
   * - `get_upo <https://apps.usos.pwr.edu.pl/developers/api/services/adm_documents/#get_upo>`__
     -
     -
   * - `receive <https://apps.usos.pwr.edu.pl/developers/api/services/adm_documents/#receive>`__
     -
     -
   * - `user_documents <https://apps.usos.pwr.edu.pl/developers/api/services/adm_documents/#user_documents>`__
     -
     -

apiref
------

.. list-table::
   :widths: 35 45 20
   :header-rows: 1

   * - Method
     - Function
     - Notes
   * - `method <https://apps.usos.pwr.edu.pl/developers/api/services/apiref/#method>`__
     - ``api_documentation_service.get_method_info``
     -
   * - `method_index <https://apps.usos.pwr.edu.pl/developers/api/services/apiref/#method_index>`__
     - ``api_documentation_service.get_method_index``
     -
   * - `module <https://apps.usos.pwr.edu.pl/developers/api/services/apiref/#module>`__
     - ``api_documentation_service.get_module_info``
     -
   * - `scopes <https://apps.usos.pwr.edu.pl/developers/api/services/apiref/#scopes>`__
     - ``api_documentation_service.get_scopes``
     -

apisrv
------

.. list-table::
   :widths: 35 45 20
   :header-rows: 1

   * - Method
     - Function
     - Notes
   * - `consumer <https://apps.usos.pwr.edu.pl/developers/api/services/apisrv/#consumer>`__
     - ``api_server_service.get_consumer_info``
     -
   * - `installation <https://apps.usos.pwr.edu.pl/developers/api/services/apisrv/#installation>`__
     -
     -
   * - `installations <https://apps.usos.pwr.edu.pl/developers/api/services/apisrv/#installations>`__
     -
     -
   * - `mobile_usos_config <https://apps.usos.pwr.edu.pl/developers/api/services/apisrv/#mobile_usos_config>`__
     -
     - 38 / 45
   * - `now <https://apps.usos.pwr.edu.pl/developers/api/services/apisrv/#now>`__
     - ``test_connection``
     -

apistlog
--------

.. list-table::
   :widths: 35 45 20
   :header-rows: 1

   * - Method
     - Function
     - Notes
   * - `formatted <https://apps.usos.pwr.edu.pl/developers/api/services/apistlog/#formatted>`__
     -
     - administrator, beta
   * - `raw <https://apps.usos.pwr.edu.pl/developers/api/services/apistlog/#raw>`__
     -
     - administrator, beta

attendance
----------

.. list-table::
   :widths: 35 45 20
   :header-rows: 1

   * - Method
     - Function
     - Notes
   * - `attendance <https://apps.usos.pwr.edu.pl/developers/api/services/attendance/#attendance>`__
     -
     - beta
   * - `attendance_list <https://apps.usos.pwr.edu.pl/developers/api/services/attendance/#attendance_list>`__
     -
     - deprecated
   * - `attendance_list2 <https://apps.usos.pwr.edu.pl/developers/api/services/attendance/#attendance_list2>`__
     -
     - beta, 41 / 45
   * - `attendance_lists <https://apps.usos.pwr.edu.pl/developers/api/services/attendance/#attendance_lists>`__
     -
     - deprecated
   * - `attendance_lists2 <https://apps.usos.pwr.edu.pl/developers/api/services/attendance/#attendance_lists2>`__
     -
     - beta, 41 / 45
   * - `attendance_registration_config <https://apps.usos.pwr.edu.pl/developers/api/services/attendance/#attendance_registration_config>`__
     -
     - beta, 17 / 45
   * - `attendance_summaries <https://apps.usos.pwr.edu.pl/developers/api/services/attendance/#attendance_summaries>`__
     -
     - beta, 41 / 45
   * - `change_list_mode <https://apps.usos.pwr.edu.pl/developers/api/services/attendance/#change_list_mode>`__
     -
     - beta
   * - `course_unit <https://apps.usos.pwr.edu.pl/developers/api/services/attendance/#course_unit>`__
     -
     - beta, 41 / 45
   * - `create_attendance_list <https://apps.usos.pwr.edu.pl/developers/api/services/attendance/#create_attendance_list>`__
     -
     - beta
   * - `create_from_tt <https://apps.usos.pwr.edu.pl/developers/api/services/attendance/#create_from_tt>`__
     -
     - deprecated
   * - `create_from_tt2 <https://apps.usos.pwr.edu.pl/developers/api/services/attendance/#create_from_tt2>`__
     -
     - beta, 41 / 45
   * - `delete_attendance <https://apps.usos.pwr.edu.pl/developers/api/services/attendance/#delete_attendance>`__
     -
     - beta, 41 / 45
   * - `delete_list <https://apps.usos.pwr.edu.pl/developers/api/services/attendance/#delete_list>`__
     -
     - beta
   * - `get_qr_code <https://apps.usos.pwr.edu.pl/developers/api/services/attendance/#get_qr_code>`__
     -
     - beta, 17 / 45
   * - `group <https://apps.usos.pwr.edu.pl/developers/api/services/attendance/#group>`__
     -
     - deprecated
   * - `group2 <https://apps.usos.pwr.edu.pl/developers/api/services/attendance/#group2>`__
     -
     - beta, 41 / 45
   * - `register_attendance <https://apps.usos.pwr.edu.pl/developers/api/services/attendance/#register_attendance>`__
     -
     - beta, 17 / 45
   * - `student_attendances <https://apps.usos.pwr.edu.pl/developers/api/services/attendance/#student_attendances>`__
     -
     - beta, 41 / 45
   * - `update_attendance <https://apps.usos.pwr.edu.pl/developers/api/services/attendance/#update_attendance>`__
     -
     - beta
   * - `update_attendance_registration_config <https://apps.usos.pwr.edu.pl/developers/api/services/attendance/#update_attendance_registration_config>`__
     -
     - beta, 17 / 45
   * - `update_attendances <https://apps.usos.pwr.edu.pl/developers/api/services/attendance/#update_attendances>`__
     -
     - beta, 41 / 45
   * - `update_student_attendances <https://apps.usos.pwr.edu.pl/developers/api/services/attendance/#update_student_attendances>`__
     -
     - beta, 41 / 45
   * - `user <https://apps.usos.pwr.edu.pl/developers/api/services/attendance/#user>`__
     -
     - deprecated
   * - `user2 <https://apps.usos.pwr.edu.pl/developers/api/services/attendance/#user2>`__
     -
     - beta, 41 / 45

blobbox
-------

.. list-table::
   :widths: 35 45 20
   :header-rows: 1

   * - Method
     - Function
     - Notes
   * - `blob <https://apps.usos.pwr.edu.pl/developers/api/services/blobbox/#blob>`__
     -
     - administrator
   * - `blobs <https://apps.usos.pwr.edu.pl/developers/api/services/blobbox/#blobs>`__
     -
     - administrator
   * - `chmod <https://apps.usos.pwr.edu.pl/developers/api/services/blobbox/#chmod>`__
     -
     - administrator
   * - `consumer <https://apps.usos.pwr.edu.pl/developers/api/services/blobbox/#consumer>`__
     -
     - administrator
   * - `delete <https://apps.usos.pwr.edu.pl/developers/api/services/blobbox/#delete>`__
     -
     - administrator
   * - `get <https://apps.usos.pwr.edu.pl/developers/api/services/blobbox/#get>`__
     -
     -
   * - `inspect_blob <https://apps.usos.pwr.edu.pl/developers/api/services/blobbox/#inspect_blob>`__
     -
     - beta
   * - `put <https://apps.usos.pwr.edu.pl/developers/api/services/blobbox/#put>`__
     -
     - administrator
   * - `put_base64 <https://apps.usos.pwr.edu.pl/developers/api/services/blobbox/#put_base64>`__
     -
     - administrator
   * - `put_sha1 <https://apps.usos.pwr.edu.pl/developers/api/services/blobbox/#put_sha1>`__
     -
     - administrator
   * - `put_text <https://apps.usos.pwr.edu.pl/developers/api/services/blobbox/#put_text>`__
     -
     - administrator
   * - `put_unsigned <https://apps.usos.pwr.edu.pl/developers/api/services/blobbox/#put_unsigned>`__
     -
     -
   * - `user <https://apps.usos.pwr.edu.pl/developers/api/services/blobbox/#user>`__
     -
     - administrator
   * - `users <https://apps.usos.pwr.edu.pl/developers/api/services/blobbox/#users>`__
     -
     - administrator
   * - `users_all <https://apps.usos.pwr.edu.pl/developers/api/services/blobbox/#users_all>`__
     -
     - administrator

calendar
--------

.. list-table::
   :widths: 35 45 20
   :header-rows: 1

   * - Method
     - Function
     - Notes
   * - `calendar_event <https://apps.usos.pwr.edu.pl/developers/api/services/calendar/#calendar_event>`__
     -
     - beta
   * - `search <https://apps.usos.pwr.edu.pl/developers/api/services/calendar/#search>`__
     -
     - beta

cards
-----

.. list-table::
   :widths: 35 45 20
   :header-rows: 1

   * - Method
     - Function
     - Notes
   * - `card <https://apps.usos.pwr.edu.pl/developers/api/services/cards/#card>`__
     -
     - administrator
   * - `check_orders_status <https://apps.usos.pwr.edu.pl/developers/api/services/cards/#check_orders_status>`__
     -
     - administrator
   * - `make_mcard_order <https://apps.usos.pwr.edu.pl/developers/api/services/cards/#make_mcard_order>`__
     -
     -
   * - `mark_student_card_prolonged <https://apps.usos.pwr.edu.pl/developers/api/services/cards/#mark_student_card_prolonged>`__
     -
     - administrator
   * - `mcard <https://apps.usos.pwr.edu.pl/developers/api/services/cards/#mcard>`__
     -
     - deprecated
   * - `mcard2 <https://apps.usos.pwr.edu.pl/developers/api/services/cards/#mcard2>`__
     -
     -
   * - `mcard_order <https://apps.usos.pwr.edu.pl/developers/api/services/cards/#mcard_order>`__
     -
     - deprecated
   * - `mcard_order2 <https://apps.usos.pwr.edu.pl/developers/api/services/cards/#mcard_order2>`__
     -
     -
   * - `revoke_mcard <https://apps.usos.pwr.edu.pl/developers/api/services/cards/#revoke_mcard>`__
     -
     -
   * - `student_card_data <https://apps.usos.pwr.edu.pl/developers/api/services/cards/#student_card_data>`__
     -
     - administrator
   * - `user <https://apps.usos.pwr.edu.pl/developers/api/services/cards/#user>`__
     -
     -
   * - `user_cards <https://apps.usos.pwr.edu.pl/developers/api/services/cards/#user_cards>`__
     -
     -

committees
----------

.. list-table::
   :widths: 35 45 20
   :header-rows: 1

   * - Method
     - Function
     - Notes
   * - `committee <https://apps.usos.pwr.edu.pl/developers/api/services/committees/#committee>`__
     -
     - beta, 43 / 45
   * - `committees_index <https://apps.usos.pwr.edu.pl/developers/api/services/committees/#committees_index>`__
     -
     - beta, 43 / 45
   * - `function <https://apps.usos.pwr.edu.pl/developers/api/services/committees/#function>`__
     -
     - beta, 43 / 45
   * - `member <https://apps.usos.pwr.edu.pl/developers/api/services/committees/#member>`__
     -
     - administrator, beta, 43 / 45

courses
-------

.. list-table::
   :widths: 35 45 20
   :header-rows: 1

   * - Method
     - Function
     - Notes
   * - `classtype <https://apps.usos.pwr.edu.pl/developers/api/services/courses/#classtype>`__
     -
     -
   * - `classtypes_index <https://apps.usos.pwr.edu.pl/developers/api/services/courses/#classtypes_index>`__
     - ``course_service.get_class_types_index``
     -
   * - `coordinator <https://apps.usos.pwr.edu.pl/developers/api/services/courses/#coordinator>`__
     -
     -
   * - `course <https://apps.usos.pwr.edu.pl/developers/api/services/courses/#course>`__
     -
     -
   * - `course2 <https://apps.usos.pwr.edu.pl/developers/api/services/courses/#course2>`__
     -
     -
   * - `course_edition <https://apps.usos.pwr.edu.pl/developers/api/services/courses/#course_edition>`__
     -
     -
   * - `course_edition2 <https://apps.usos.pwr.edu.pl/developers/api/services/courses/#course_edition2>`__
     -
     -
   * - `course_unit <https://apps.usos.pwr.edu.pl/developers/api/services/courses/#course_unit>`__
     -
     -
   * - `courses <https://apps.usos.pwr.edu.pl/developers/api/services/courses/#courses>`__
     - ``course_service.get_courses``
     -
   * - `is_coordinator <https://apps.usos.pwr.edu.pl/developers/api/services/courses/#is_coordinator>`__
     -
     -
   * - `is_lecturer <https://apps.usos.pwr.edu.pl/developers/api/services/courses/#is_lecturer>`__
     -
     -
   * - `is_participant <https://apps.usos.pwr.edu.pl/developers/api/services/courses/#is_participant>`__
     -
     -
   * - `search <https://apps.usos.pwr.edu.pl/developers/api/services/courses/#search>`__
     -
     -
   * - `unit <https://apps.usos.pwr.edu.pl/developers/api/services/courses/#unit>`__
     -
     -
   * - `units <https://apps.usos.pwr.edu.pl/developers/api/services/courses/#units>`__
     -
     -
   * - `user <https://apps.usos.pwr.edu.pl/developers/api/services/courses/#user>`__
     - ``course_service.get_user_course_editions``
     - beta
   * - `user_ects_points <https://apps.usos.pwr.edu.pl/developers/api/services/courses/#user_ects_points>`__
     - ``course_service.get_user_courses_ects``
     -

credits
-------

.. list-table::
   :widths: 35 45 20
   :header-rows: 1

   * - Method
     - Function
     - Notes
   * - `student_programme <https://apps.usos.pwr.edu.pl/developers/api/services/credits/#student_programme>`__
     -
     - administrator
   * - `used_sum <https://apps.usos.pwr.edu.pl/developers/api/services/credits/#used_sum>`__
     -
     -

crstests
--------

.. list-table::
   :widths: 35 45 20
   :header-rows: 1

   * - Method
     - Function
     - Notes
   * - `all_user_grades <https://apps.usos.pwr.edu.pl/developers/api/services/crstests/#all_user_grades>`__
     -
     - administrator, beta
   * - `all_user_points <https://apps.usos.pwr.edu.pl/developers/api/services/crstests/#all_user_points>`__
     -
     - administrator, beta
   * - `change_folder_node_permissions <https://apps.usos.pwr.edu.pl/developers/api/services/crstests/#change_folder_node_permissions>`__
     -
     - beta
   * - `change_folder_node_properties <https://apps.usos.pwr.edu.pl/developers/api/services/crstests/#change_folder_node_properties>`__
     -
     - beta
   * - `change_grade_node_permissions <https://apps.usos.pwr.edu.pl/developers/api/services/crstests/#change_grade_node_permissions>`__
     -
     - beta
   * - `change_grade_node_properties <https://apps.usos.pwr.edu.pl/developers/api/services/crstests/#change_grade_node_properties>`__
     -
     - beta
   * - `change_root_node_permissions <https://apps.usos.pwr.edu.pl/developers/api/services/crstests/#change_root_node_permissions>`__
     -
     - beta
   * - `change_root_node_properties <https://apps.usos.pwr.edu.pl/developers/api/services/crstests/#change_root_node_properties>`__
     -
     - beta
   * - `change_task_node_permissions <https://apps.usos.pwr.edu.pl/developers/api/services/crstests/#change_task_node_permissions>`__
     -
     - beta
   * - `change_task_node_properties <https://apps.usos.pwr.edu.pl/developers/api/services/crstests/#change_task_node_properties>`__
     -
     - beta
   * - `connect_template_to_course_edition <https://apps.usos.pwr.edu.pl/developers/api/services/crstests/#connect_template_to_course_edition>`__
     -
     - administrator, beta
   * - `course_test <https://apps.usos.pwr.edu.pl/developers/api/services/crstests/#course_test>`__
     -
     -
   * - `create_folder_node <https://apps.usos.pwr.edu.pl/developers/api/services/crstests/#create_folder_node>`__
     -
     - administrator, beta
   * - `create_grade_node <https://apps.usos.pwr.edu.pl/developers/api/services/crstests/#create_grade_node>`__
     -
     - administrator, beta
   * - `create_root_node <https://apps.usos.pwr.edu.pl/developers/api/services/crstests/#create_root_node>`__
     -
     - administrator, beta
   * - `create_task_node <https://apps.usos.pwr.edu.pl/developers/api/services/crstests/#create_task_node>`__
     -
     - administrator, beta
   * - `delete_subtree <https://apps.usos.pwr.edu.pl/developers/api/services/crstests/#delete_subtree>`__
     -
     - administrator, beta
   * - `duplicate_subtree <https://apps.usos.pwr.edu.pl/developers/api/services/crstests/#duplicate_subtree>`__
     -
     - administrator, beta
   * - `duplicate_tree <https://apps.usos.pwr.edu.pl/developers/api/services/crstests/#duplicate_tree>`__
     -
     - administrator, beta
   * - `examinee <https://apps.usos.pwr.edu.pl/developers/api/services/crstests/#examinee>`__
     -
     -
   * - `folder_node <https://apps.usos.pwr.edu.pl/developers/api/services/crstests/#folder_node>`__
     -
     - beta
   * - `folder_node_details <https://apps.usos.pwr.edu.pl/developers/api/services/crstests/#folder_node_details>`__
     -
     -
   * - `grade_node <https://apps.usos.pwr.edu.pl/developers/api/services/crstests/#grade_node>`__
     -
     - beta
   * - `grade_node_details <https://apps.usos.pwr.edu.pl/developers/api/services/crstests/#grade_node_details>`__
     -
     -
   * - `groups <https://apps.usos.pwr.edu.pl/developers/api/services/crstests/#groups>`__
     -
     - beta
   * - `lecturer <https://apps.usos.pwr.edu.pl/developers/api/services/crstests/#lecturer>`__
     -
     - beta
   * - `lecturer2 <https://apps.usos.pwr.edu.pl/developers/api/services/crstests/#lecturer2>`__
     -
     -
   * - `move_node <https://apps.usos.pwr.edu.pl/developers/api/services/crstests/#move_node>`__
     -
     - administrator, beta
   * - `node <https://apps.usos.pwr.edu.pl/developers/api/services/crstests/#node>`__
     -
     - deprecated
   * - `node2 <https://apps.usos.pwr.edu.pl/developers/api/services/crstests/#node2>`__
     -
     -
   * - `node_grades <https://apps.usos.pwr.edu.pl/developers/api/services/crstests/#node_grades>`__
     -
     - administrator, beta
   * - `node_points <https://apps.usos.pwr.edu.pl/developers/api/services/crstests/#node_points>`__
     -
     - administrator, beta
   * - `node_stats <https://apps.usos.pwr.edu.pl/developers/api/services/crstests/#node_stats>`__
     -
     -
   * - `participant <https://apps.usos.pwr.edu.pl/developers/api/services/crstests/#participant>`__
     -
     - beta
   * - `participant2 <https://apps.usos.pwr.edu.pl/developers/api/services/crstests/#participant2>`__
     -
     -
   * - `public_templates <https://apps.usos.pwr.edu.pl/developers/api/services/crstests/#public_templates>`__
     -
     - beta
   * - `root_node <https://apps.usos.pwr.edu.pl/developers/api/services/crstests/#root_node>`__
     -
     - beta
   * - `root_nodes <https://apps.usos.pwr.edu.pl/developers/api/services/crstests/#root_nodes>`__
     -
     - beta
   * - `student_grade <https://apps.usos.pwr.edu.pl/developers/api/services/crstests/#student_grade>`__
     -
     -
   * - `student_point <https://apps.usos.pwr.edu.pl/developers/api/services/crstests/#student_point>`__
     -
     -
   * - `subscribe <https://apps.usos.pwr.edu.pl/developers/api/services/crstests/#subscribe>`__
     -
     - beta
   * - `task_node <https://apps.usos.pwr.edu.pl/developers/api/services/crstests/#task_node>`__
     -
     - beta
   * - `task_node_details <https://apps.usos.pwr.edu.pl/developers/api/services/crstests/#task_node_details>`__
     -
     -
   * - `test_algorithm <https://apps.usos.pwr.edu.pl/developers/api/services/crstests/#test_algorithm>`__
     -
     - 41 / 45
   * - `unsubscribe <https://apps.usos.pwr.edu.pl/developers/api/services/crstests/#unsubscribe>`__
     -
     - beta
   * - `update_grades <https://apps.usos.pwr.edu.pl/developers/api/services/crstests/#update_grades>`__
     -
     - beta
   * - `update_points <https://apps.usos.pwr.edu.pl/developers/api/services/crstests/#update_points>`__
     -
     - beta
   * - `user_grade <https://apps.usos.pwr.edu.pl/developers/api/services/crstests/#user_grade>`__
     -
     - beta
   * - `user_grade_modified <https://apps.usos.pwr.edu.pl/developers/api/services/crstests/#user_grade_modified>`__
     -
     - administrator, beta
   * - `user_grades <https://apps.usos.pwr.edu.pl/developers/api/services/crstests/#user_grades>`__
     -
     - beta
   * - `user_grades_modified <https://apps.usos.pwr.edu.pl/developers/api/services/crstests/#user_grades_modified>`__
     -
     - administrator, beta
   * - `user_point <https://apps.usos.pwr.edu.pl/developers/api/services/crstests/#user_point>`__
     -
     - beta
   * - `user_point_modified <https://apps.usos.pwr.edu.pl/developers/api/services/crstests/#user_point_modified>`__
     -
     - administrator, beta
   * - `user_points <https://apps.usos.pwr.edu.pl/developers/api/services/crstests/#user_points>`__
     -
     - beta
   * - `user_points_modified <https://apps.usos.pwr.edu.pl/developers/api/services/crstests/#user_points_modified>`__
     -
     - administrator, beta

csgroups
--------

.. list-table::
   :widths: 35 45 20
   :header-rows: 1

   * - Method
     - Function
     - Notes
   * - `create <https://apps.usos.pwr.edu.pl/developers/api/services/csgroups/#create>`__
     -
     - beta
   * - `custom_group <https://apps.usos.pwr.edu.pl/developers/api/services/csgroups/#custom_group>`__
     -
     - beta
   * - `custom_groups <https://apps.usos.pwr.edu.pl/developers/api/services/csgroups/#custom_groups>`__
     -
     - beta
   * - `delete <https://apps.usos.pwr.edu.pl/developers/api/services/csgroups/#delete>`__
     -
     - beta
   * - `update <https://apps.usos.pwr.edu.pl/developers/api/services/csgroups/#update>`__
     -
     - beta
   * - `user <https://apps.usos.pwr.edu.pl/developers/api/services/csgroups/#user>`__
     -
     - beta

emrex
-----

.. list-table::
   :widths: 35 45 20
   :header-rows: 1

   * - Method
     - Function
     - Notes
   * - `delete_elmo <https://apps.usos.pwr.edu.pl/developers/api/services/emrex/#delete_elmo>`__
     -
     - administrator, beta
   * - `get_elmo <https://apps.usos.pwr.edu.pl/developers/api/services/emrex/#get_elmo>`__
     -
     - administrator, beta
   * - `put_elmo <https://apps.usos.pwr.edu.pl/developers/api/services/emrex/#put_elmo>`__
     -
     - administrator, beta
   * - `save_as_document <https://apps.usos.pwr.edu.pl/developers/api/services/emrex/#save_as_document>`__
     -
     - administrator, beta

events
------

.. list-table::
   :widths: 35 45 20
   :header-rows: 1

   * - Method
     - Function
     - Notes
   * - `notifier_status <https://apps.usos.pwr.edu.pl/developers/api/services/events/#notifier_status>`__
     -
     - beta
   * - `register_fcm_token <https://apps.usos.pwr.edu.pl/developers/api/services/events/#register_fcm_token>`__
     -
     - beta
   * - `registered_fcm_tokens <https://apps.usos.pwr.edu.pl/developers/api/services/events/#registered_fcm_tokens>`__
     -
     - beta
   * - `subscribe_event <https://apps.usos.pwr.edu.pl/developers/api/services/events/#subscribe_event>`__
     -
     - beta
   * - `subscriptions <https://apps.usos.pwr.edu.pl/developers/api/services/events/#subscriptions>`__
     -
     - beta
   * - `test_my_fcm <https://apps.usos.pwr.edu.pl/developers/api/services/events/#test_my_fcm>`__
     -
     - beta
   * - `unsubscribe <https://apps.usos.pwr.edu.pl/developers/api/services/events/#unsubscribe>`__
     -
     - beta

events2
-------

.. list-table::
   :widths: 35 45 20
   :header-rows: 1

   * - Method
     - Function
     - Notes
   * - `add_recipient <https://apps.usos.pwr.edu.pl/developers/api/services/events2/#add_recipient>`__
     -
     -
   * - `delete_recipient <https://apps.usos.pwr.edu.pl/developers/api/services/events2/#delete_recipient>`__
     -
     -
   * - `delete_statement <https://apps.usos.pwr.edu.pl/developers/api/services/events2/#delete_statement>`__
     -
     -
   * - `distribution_channel <https://apps.usos.pwr.edu.pl/developers/api/services/events2/#distribution_channel>`__
     -
     -
   * - `event_channel <https://apps.usos.pwr.edu.pl/developers/api/services/events2/#event_channel>`__
     -
     -
   * - `event_channel_preference <https://apps.usos.pwr.edu.pl/developers/api/services/events2/#event_channel_preference>`__
     -
     -
   * - `event_preference <https://apps.usos.pwr.edu.pl/developers/api/services/events2/#event_preference>`__
     -
     -
   * - `event_type <https://apps.usos.pwr.edu.pl/developers/api/services/events2/#event_type>`__
     -
     -
   * - `event_type_schedule <https://apps.usos.pwr.edu.pl/developers/api/services/events2/#event_type_schedule>`__
     -
     -
   * - `event_types_index <https://apps.usos.pwr.edu.pl/developers/api/services/events2/#event_types_index>`__
     -
     -
   * - `generate_one_time_code <https://apps.usos.pwr.edu.pl/developers/api/services/events2/#generate_one_time_code>`__
     -
     -
   * - `generate_one_time_code2 <https://apps.usos.pwr.edu.pl/developers/api/services/events2/#generate_one_time_code2>`__
     -
     -
   * - `latest_notifications <https://apps.usos.pwr.edu.pl/developers/api/services/events2/#latest_notifications>`__
     -
     -
   * - `notification_channels_index <https://apps.usos.pwr.edu.pl/developers/api/services/events2/#notification_channels_index>`__
     -
     -
   * - `notifications_schedule <https://apps.usos.pwr.edu.pl/developers/api/services/events2/#notifications_schedule>`__
     -
     -
   * - `notifications_schedule_index <https://apps.usos.pwr.edu.pl/developers/api/services/events2/#notifications_schedule_index>`__
     -
     -
   * - `personalized_statements <https://apps.usos.pwr.edu.pl/developers/api/services/events2/#personalized_statements>`__
     -
     -
   * - `search_statements <https://apps.usos.pwr.edu.pl/developers/api/services/events2/#search_statements>`__
     -
     -
   * - `send_notification <https://apps.usos.pwr.edu.pl/developers/api/services/events2/#send_notification>`__
     -
     - administrator
   * - `statement <https://apps.usos.pwr.edu.pl/developers/api/services/events2/#statement>`__
     -
     -
   * - `update_event_channel <https://apps.usos.pwr.edu.pl/developers/api/services/events2/#update_event_channel>`__
     -
     -
   * - `update_event_schedule <https://apps.usos.pwr.edu.pl/developers/api/services/events2/#update_event_schedule>`__
     -
     -
   * - `update_event_type <https://apps.usos.pwr.edu.pl/developers/api/services/events2/#update_event_type>`__
     -
     -
   * - `update_statement <https://apps.usos.pwr.edu.pl/developers/api/services/events2/#update_statement>`__
     -
     -
   * - `update_user_preference <https://apps.usos.pwr.edu.pl/developers/api/services/events2/#update_user_preference>`__
     -
     -
   * - `user_preferences <https://apps.usos.pwr.edu.pl/developers/api/services/events2/#user_preferences>`__
     -
     -
   * - `validate_one_time_code <https://apps.usos.pwr.edu.pl/developers/api/services/events2/#validate_one_time_code>`__
     -
     -

examrep
-------

.. list-table::
   :widths: 35 45 20
   :header-rows: 1

   * - Method
     - Function
     - Notes
   * - `course_edition <https://apps.usos.pwr.edu.pl/developers/api/services/examrep/#course_edition>`__
     - ``exam_report_service.get_course_edition_exam_report``
     - deprecated
   * - `course_edition2 <https://apps.usos.pwr.edu.pl/developers/api/services/examrep/#course_edition2>`__
     - ``exam_report_service.get_course_edition_exam_reports``
     -
   * - `exam <https://apps.usos.pwr.edu.pl/developers/api/services/examrep/#exam>`__
     - ``exam_report_service.get_legacy_exam_report``
     -
   * - `exam_session <https://apps.usos.pwr.edu.pl/developers/api/services/examrep/#exam_session>`__
     - ``exam_report_service.get_legacy_exam_session``
     -
   * - `user <https://apps.usos.pwr.edu.pl/developers/api/services/examrep/#user>`__
     - ``exam_report_service.get_legacy_user_exam_reports``
     -
   * - `user2 <https://apps.usos.pwr.edu.pl/developers/api/services/examrep/#user2>`__
     - ``exam_report_service.get_raw_user_exam_reports``
     -

examrep2
--------

.. list-table::
   :widths: 35 45 20
   :header-rows: 1

   * - Method
     - Function
     - Notes
   * - `class_group <https://apps.usos.pwr.edu.pl/developers/api/services/examrep2/#class_group>`__
     - ``exam_report_service.get_class_group``
     -
   * - `examinee <https://apps.usos.pwr.edu.pl/developers/api/services/examrep2/#examinee>`__
     - ``exam_report_service.get_examinee_exam_reports``
     -
   * - `examrep <https://apps.usos.pwr.edu.pl/developers/api/services/examrep2/#examrep>`__
     - ``exam_report_service.get_exam_report``
     -
   * - `examrep_session <https://apps.usos.pwr.edu.pl/developers/api/services/examrep2/#examrep_session>`__
     - ``exam_report_service.get_exam_report_session``
     -
   * - `examrep_session_access <https://apps.usos.pwr.edu.pl/developers/api/services/examrep2/#examrep_session_access>`__
     - ``exam_report_service.get_exam_report_session_access``
     -
   * - `examrep_type <https://apps.usos.pwr.edu.pl/developers/api/services/examrep2/#examrep_type>`__
     - ``exam_report_service.get_exam_report_type``
     -
   * - `grade_type <https://apps.usos.pwr.edu.pl/developers/api/services/examrep2/#grade_type>`__
     - ``exam_report_service.get_grade_type``
     -
   * - `grade_value <https://apps.usos.pwr.edu.pl/developers/api/services/examrep2/#grade_value>`__
     - ``exam_report_service.get_grade_value``
     -
   * - `grader <https://apps.usos.pwr.edu.pl/developers/api/services/examrep2/#grader>`__
     - ``exam_report_service.get_grader_exam_reports``
     -
   * - `student_grade <https://apps.usos.pwr.edu.pl/developers/api/services/examrep2/#student_grade>`__
     - ``exam_report_service.get_student_grade``
     -
   * - `student_grades <https://apps.usos.pwr.edu.pl/developers/api/services/examrep2/#student_grades>`__
     - ``exam_report_service.get_student_grades``
     -
   * - `update_student_grade <https://apps.usos.pwr.edu.pl/developers/api/services/examrep2/#update_student_grade>`__
     - ``exam_report_service.update_student_grade``
     - beta
   * - `user_grade <https://apps.usos.pwr.edu.pl/developers/api/services/examrep2/#user_grade>`__
     - ``exam_report_service.get_user_grade``
     -

exams
-----

.. list-table::
   :widths: 35 45 20
   :header-rows: 1

   * - Method
     - Function
     - Notes
   * - `active_examination_sessions <https://apps.usos.pwr.edu.pl/developers/api/services/exams/#active_examination_sessions>`__
     -
     - administrator, beta
   * - `administrator <https://apps.usos.pwr.edu.pl/developers/api/services/exams/#administrator>`__
     -
     - beta
   * - `batch_register_exam <https://apps.usos.pwr.edu.pl/developers/api/services/exams/#batch_register_exam>`__
     -
     - administrator, beta
   * - `batch_registration <https://apps.usos.pwr.edu.pl/developers/api/services/exams/#batch_registration>`__
     -
     - administrator, beta
   * - `batch_unregister_exam <https://apps.usos.pwr.edu.pl/developers/api/services/exams/#batch_unregister_exam>`__
     -
     - administrator, beta
   * - `condition <https://apps.usos.pwr.edu.pl/developers/api/services/exams/#condition>`__
     -
     - beta
   * - `exam <https://apps.usos.pwr.edu.pl/developers/api/services/exams/#exam>`__
     -
     - beta
   * - `exam_group <https://apps.usos.pwr.edu.pl/developers/api/services/exams/#exam_group>`__
     -
     - beta
   * - `examination_session <https://apps.usos.pwr.edu.pl/developers/api/services/exams/#examination_session>`__
     -
     - beta
   * - `examination_sessions <https://apps.usos.pwr.edu.pl/developers/api/services/exams/#examination_sessions>`__
     -
     - beta
   * - `exams <https://apps.usos.pwr.edu.pl/developers/api/services/exams/#exams>`__
     -
     - beta
   * - `faculty_examination_sessions <https://apps.usos.pwr.edu.pl/developers/api/services/exams/#faculty_examination_sessions>`__
     -
     - administrator, beta
   * - `group <https://apps.usos.pwr.edu.pl/developers/api/services/exams/#group>`__
     -
     - beta
   * - `search_exams_registrations <https://apps.usos.pwr.edu.pl/developers/api/services/exams/#search_exams_registrations>`__
     -
     - beta
   * - `slot <https://apps.usos.pwr.edu.pl/developers/api/services/exams/#slot>`__
     -
     - beta
   * - `student_exams <https://apps.usos.pwr.edu.pl/developers/api/services/exams/#student_exams>`__
     -
     - beta
   * - `user <https://apps.usos.pwr.edu.pl/developers/api/services/exams/#user>`__
     -
     - administrator, beta

fac
---

.. list-table::
   :widths: 35 45 20
   :header-rows: 1

   * - Method
     - Function
     - Notes
   * - `factsheet_get <https://apps.usos.pwr.edu.pl/developers/api/services/fac/#factsheet_get>`__
     -
     -
   * - `faculties <https://apps.usos.pwr.edu.pl/developers/api/services/fac/#faculties>`__
     -
     -
   * - `faculty <https://apps.usos.pwr.edu.pl/developers/api/services/fac/#faculty>`__
     -
     -
   * - `resolve_facpattern <https://apps.usos.pwr.edu.pl/developers/api/services/fac/#resolve_facpattern>`__
     -
     -
   * - `search <https://apps.usos.pwr.edu.pl/developers/api/services/fac/#search>`__
     -
     -
   * - `subfaculties_deep <https://apps.usos.pwr.edu.pl/developers/api/services/fac/#subfaculties_deep>`__
     -
     -

facperms
--------

.. list-table::
   :widths: 35 45 20
   :header-rows: 1

   * - Method
     - Function
     - Notes
   * - `delete <https://apps.usos.pwr.edu.pl/developers/api/services/facperms/#delete>`__
     -
     - administrator, beta
   * - `effective_fac_ids <https://apps.usos.pwr.edu.pl/developers/api/services/facperms/#effective_fac_ids>`__
     -
     - administrator, beta
   * - `fpclass <https://apps.usos.pwr.edu.pl/developers/api/services/facperms/#fpclass>`__
     -
     - beta
   * - `fpclass_index <https://apps.usos.pwr.edu.pl/developers/api/services/facperms/#fpclass_index>`__
     -
     - beta
   * - `fpclasses <https://apps.usos.pwr.edu.pl/developers/api/services/facperms/#fpclasses>`__
     -
     - beta
   * - `has_facperm <https://apps.usos.pwr.edu.pl/developers/api/services/facperms/#has_facperm>`__
     -
     - beta
   * - `replace <https://apps.usos.pwr.edu.pl/developers/api/services/facperms/#replace>`__
     -
     - administrator, beta
   * - `select <https://apps.usos.pwr.edu.pl/developers/api/services/facperms/#select>`__
     -
     - administrator, beta

fileshare
---------

.. list-table::
   :widths: 35 45 20
   :header-rows: 1

   * - Method
     - Function
     - Notes
   * - `create_link <https://apps.usos.pwr.edu.pl/developers/api/services/fileshare/#create_link>`__
     -
     - administrator
   * - `parse_link <https://apps.usos.pwr.edu.pl/developers/api/services/fileshare/#parse_link>`__
     -
     -
   * - `set_404 <https://apps.usos.pwr.edu.pl/developers/api/services/fileshare/#set_404>`__
     -
     - administrator

geo
---

.. list-table::
   :widths: 35 45 20
   :header-rows: 1

   * - Method
     - Function
     - Notes
   * - `building <https://apps.usos.pwr.edu.pl/developers/api/services/geo/#building>`__
     -
     - deprecated
   * - `building2 <https://apps.usos.pwr.edu.pl/developers/api/services/geo/#building2>`__
     -
     -
   * - `building_index <https://apps.usos.pwr.edu.pl/developers/api/services/geo/#building_index>`__
     -
     -
   * - `buildings <https://apps.usos.pwr.edu.pl/developers/api/services/geo/#buildings>`__
     -
     - deprecated
   * - `buildings2 <https://apps.usos.pwr.edu.pl/developers/api/services/geo/#buildings2>`__
     -
     -
   * - `room <https://apps.usos.pwr.edu.pl/developers/api/services/geo/#room>`__
     -
     -
   * - `rooms <https://apps.usos.pwr.edu.pl/developers/api/services/geo/#rooms>`__
     -
     -
   * - `staticmap <https://apps.usos.pwr.edu.pl/developers/api/services/geo/#staticmap>`__
     -
     - administrator, beta

grades
------

.. list-table::
   :widths: 35 45 20
   :header-rows: 1

   * - Method
     - Function
     - Notes
   * - `course_edition <https://apps.usos.pwr.edu.pl/developers/api/services/grades/#course_edition>`__
     -
     - deprecated
   * - `course_edition2 <https://apps.usos.pwr.edu.pl/developers/api/services/grades/#course_edition2>`__
     -
     -
   * - `exam <https://apps.usos.pwr.edu.pl/developers/api/services/grades/#exam>`__
     -
     -
   * - `grade <https://apps.usos.pwr.edu.pl/developers/api/services/grades/#grade>`__
     -
     -
   * - `grade_type <https://apps.usos.pwr.edu.pl/developers/api/services/grades/#grade_type>`__
     -
     -
   * - `grade_type_index <https://apps.usos.pwr.edu.pl/developers/api/services/grades/#grade_type_index>`__
     -
     -
   * - `grade_types <https://apps.usos.pwr.edu.pl/developers/api/services/grades/#grade_types>`__
     -
     -
   * - `latest <https://apps.usos.pwr.edu.pl/developers/api/services/grades/#latest>`__
     -
     -
   * - `terms <https://apps.usos.pwr.edu.pl/developers/api/services/grades/#terms>`__
     -
     - deprecated
   * - `terms2 <https://apps.usos.pwr.edu.pl/developers/api/services/grades/#terms2>`__
     - ``grade_service.get_grades_by_terms``
     -
   * - `update_grade <https://apps.usos.pwr.edu.pl/developers/api/services/grades/#update_grade>`__
     -
     - administrator, beta

groups
------

.. list-table::
   :widths: 35 45 20
   :header-rows: 1

   * - Method
     - Function
     - Notes
   * - `class_group <https://apps.usos.pwr.edu.pl/developers/api/services/groups/#class_group>`__
     -
     -
   * - `common_groups <https://apps.usos.pwr.edu.pl/developers/api/services/groups/#common_groups>`__
     -
     - beta
   * - `group <https://apps.usos.pwr.edu.pl/developers/api/services/groups/#group>`__
     - ``group_service.get_group_by_id``
     -
   * - `groups <https://apps.usos.pwr.edu.pl/developers/api/services/groups/#groups>`__
     - ``group_service.get_groups_by_ids``
     -
   * - `is_lecturer <https://apps.usos.pwr.edu.pl/developers/api/services/groups/#is_lecturer>`__
     -
     -
   * - `is_participant <https://apps.usos.pwr.edu.pl/developers/api/services/groups/#is_participant>`__
     -
     -
   * - `lecturer <https://apps.usos.pwr.edu.pl/developers/api/services/groups/#lecturer>`__
     - ``group_service.get_groups_for_lecturer``
     -
   * - `participant <https://apps.usos.pwr.edu.pl/developers/api/services/groups/#participant>`__
     - ``group_service.get_groups_for_participant``
     -
   * - `user <https://apps.usos.pwr.edu.pl/developers/api/services/groups/#user>`__
     - ``group_service.get_groups_for_user``
     -

guide
-----

.. list-table::
   :widths: 35 45 20
   :header-rows: 1

   * - Method
     - Function
     - Notes
   * - `chapter <https://apps.usos.pwr.edu.pl/developers/api/services/guide/#chapter>`__
     -
     - beta
   * - `chapters <https://apps.usos.pwr.edu.pl/developers/api/services/guide/#chapters>`__
     -
     - beta
   * - `entries <https://apps.usos.pwr.edu.pl/developers/api/services/guide/#entries>`__
     -
     - beta
   * - `entry <https://apps.usos.pwr.edu.pl/developers/api/services/guide/#entry>`__
     -
     - beta
   * - `guide <https://apps.usos.pwr.edu.pl/developers/api/services/guide/#guide>`__
     -
     - beta
   * - `page <https://apps.usos.pwr.edu.pl/developers/api/services/guide/#page>`__
     -
     - beta
   * - `pages <https://apps.usos.pwr.edu.pl/developers/api/services/guide/#pages>`__
     -
     - beta

housing
-------

.. list-table::
   :widths: 35 45 20
   :header-rows: 1

   * - Method
     - Function
     - Notes
   * - `allocation_period <https://apps.usos.pwr.edu.pl/developers/api/services/housing/#allocation_period>`__
     -
     - beta
   * - `allocation_period_index <https://apps.usos.pwr.edu.pl/developers/api/services/housing/#allocation_period_index>`__
     -
     - beta
   * - `allocation_periods <https://apps.usos.pwr.edu.pl/developers/api/services/housing/#allocation_periods>`__
     -
     - beta
   * - `assignment <https://apps.usos.pwr.edu.pl/developers/api/services/housing/#assignment>`__
     -
     - beta
   * - `assignment_extend <https://apps.usos.pwr.edu.pl/developers/api/services/housing/#assignment_extend>`__
     -
     - beta
   * - `assignments <https://apps.usos.pwr.edu.pl/developers/api/services/housing/#assignments>`__
     -
     - beta
   * - `check_in <https://apps.usos.pwr.edu.pl/developers/api/services/housing/#check_in>`__
     -
     - beta
   * - `check_out <https://apps.usos.pwr.edu.pl/developers/api/services/housing/#check_out>`__
     -
     - beta
   * - `dormitories <https://apps.usos.pwr.edu.pl/developers/api/services/housing/#dormitories>`__
     -
     - beta
   * - `dormitory <https://apps.usos.pwr.edu.pl/developers/api/services/housing/#dormitory>`__
     -
     - beta
   * - `dormitory_index <https://apps.usos.pwr.edu.pl/developers/api/services/housing/#dormitory_index>`__
     -
     - beta
   * - `dormitory_user <https://apps.usos.pwr.edu.pl/developers/api/services/housing/#dormitory_user>`__
     -
     - beta
   * - `dormitory_users <https://apps.usos.pwr.edu.pl/developers/api/services/housing/#dormitory_users>`__
     -
     - beta
   * - `dormroom <https://apps.usos.pwr.edu.pl/developers/api/services/housing/#dormroom>`__
     -
     - beta
   * - `dormroom_type <https://apps.usos.pwr.edu.pl/developers/api/services/housing/#dormroom_type>`__
     -
     - beta
   * - `dormroom_type_index <https://apps.usos.pwr.edu.pl/developers/api/services/housing/#dormroom_type_index>`__
     -
     - beta
   * - `dormroom_types <https://apps.usos.pwr.edu.pl/developers/api/services/housing/#dormroom_types>`__
     -
     - beta
   * - `dormrooms <https://apps.usos.pwr.edu.pl/developers/api/services/housing/#dormrooms>`__
     -
     - beta
   * - `residence <https://apps.usos.pwr.edu.pl/developers/api/services/housing/#residence>`__
     -
     - beta
   * - `residences <https://apps.usos.pwr.edu.pl/developers/api/services/housing/#residences>`__
     -
     - beta
   * - `resident_type <https://apps.usos.pwr.edu.pl/developers/api/services/housing/#resident_type>`__
     -
     - beta
   * - `resident_type_index <https://apps.usos.pwr.edu.pl/developers/api/services/housing/#resident_type_index>`__
     -
     - beta
   * - `resident_types <https://apps.usos.pwr.edu.pl/developers/api/services/housing/#resident_types>`__
     -
     - beta
   * - `unused_assignment_ids <https://apps.usos.pwr.edu.pl/developers/api/services/housing/#unused_assignment_ids>`__
     -
     - beta

instaddr
--------

.. list-table::
   :widths: 35 45 20
   :header-rows: 1

   * - Method
     - Function
     - Notes
   * - `all <https://apps.usos.pwr.edu.pl/developers/api/services/instaddr/#all>`__
     -
     - administrator, beta
   * - `create <https://apps.usos.pwr.edu.pl/developers/api/services/instaddr/#create>`__
     -
     - administrator, beta
   * - `delete <https://apps.usos.pwr.edu.pl/developers/api/services/instaddr/#delete>`__
     -
     - administrator, beta
   * - `inst_address <https://apps.usos.pwr.edu.pl/developers/api/services/instaddr/#inst_address>`__
     -
     - beta
   * - `inst_addresses <https://apps.usos.pwr.edu.pl/developers/api/services/instaddr/#inst_addresses>`__
     -
     - administrator, beta
   * - `update <https://apps.usos.pwr.edu.pl/developers/api/services/instaddr/#update>`__
     -
     - administrator, beta
   * - `update_user <https://apps.usos.pwr.edu.pl/developers/api/services/instaddr/#update_user>`__
     -
     - administrator, beta
   * - `user <https://apps.usos.pwr.edu.pl/developers/api/services/instaddr/#user>`__
     -
     - administrator, beta

internships
-----------

.. list-table::
   :widths: 35 45 20
   :header-rows: 1

   * - Method
     - Function
     - Notes
   * - `create_company <https://apps.usos.pwr.edu.pl/developers/api/services/internships/#create_company>`__
     -
     - administrator, beta
   * - `update_company <https://apps.usos.pwr.edu.pl/developers/api/services/internships/#update_company>`__
     -
     - administrator, beta

mailclient
----------

.. list-table::
   :widths: 35 45 20
   :header-rows: 1

   * - Method
     - Function
     - Notes
   * - `attachment <https://apps.usos.pwr.edu.pl/developers/api/services/mailclient/#attachment>`__
     -
     -
   * - `attachments <https://apps.usos.pwr.edu.pl/developers/api/services/mailclient/#attachments>`__
     -
     -
   * - `case_category <https://apps.usos.pwr.edu.pl/developers/api/services/mailclient/#case_category>`__
     -
     -
   * - `cases_categories <https://apps.usos.pwr.edu.pl/developers/api/services/mailclient/#cases_categories>`__
     -
     -
   * - `copy_message <https://apps.usos.pwr.edu.pl/developers/api/services/mailclient/#copy_message>`__
     -
     -
   * - `create_and_send_message <https://apps.usos.pwr.edu.pl/developers/api/services/mailclient/#create_and_send_message>`__
     -
     -
   * - `create_message <https://apps.usos.pwr.edu.pl/developers/api/services/mailclient/#create_message>`__
     -
     -
   * - `delete_attachments <https://apps.usos.pwr.edu.pl/developers/api/services/mailclient/#delete_attachments>`__
     -
     -
   * - `delete_messages <https://apps.usos.pwr.edu.pl/developers/api/services/mailclient/#delete_messages>`__
     -
     -
   * - `message <https://apps.usos.pwr.edu.pl/developers/api/services/mailclient/#message>`__
     -
     -
   * - `message_address_limit <https://apps.usos.pwr.edu.pl/developers/api/services/mailclient/#message_address_limit>`__
     -
     -
   * - `messages <https://apps.usos.pwr.edu.pl/developers/api/services/mailclient/#messages>`__
     -
     -
   * - `put_attachment <https://apps.usos.pwr.edu.pl/developers/api/services/mailclient/#put_attachment>`__
     -
     -
   * - `recipients <https://apps.usos.pwr.edu.pl/developers/api/services/mailclient/#recipients>`__
     -
     -
   * - `recipients_group <https://apps.usos.pwr.edu.pl/developers/api/services/mailclient/#recipients_group>`__
     -
     -
   * - `refresh_recipients <https://apps.usos.pwr.edu.pl/developers/api/services/mailclient/#refresh_recipients>`__
     -
     -
   * - `retry_send_message <https://apps.usos.pwr.edu.pl/developers/api/services/mailclient/#retry_send_message>`__
     -
     -
   * - `send_message <https://apps.usos.pwr.edu.pl/developers/api/services/mailclient/#send_message>`__
     -
     -
   * - `update_attachment <https://apps.usos.pwr.edu.pl/developers/api/services/mailclient/#update_attachment>`__
     -
     -
   * - `update_message <https://apps.usos.pwr.edu.pl/developers/api/services/mailclient/#update_message>`__
     -
     -
   * - `update_recipients_group <https://apps.usos.pwr.edu.pl/developers/api/services/mailclient/#update_recipients_group>`__
     -
     -
   * - `user <https://apps.usos.pwr.edu.pl/developers/api/services/mailclient/#user>`__
     -
     -

mailing
-------

.. list-table::
   :widths: 35 45 20
   :header-rows: 1

   * - Method
     - Function
     - Notes
   * - `check_message_status <https://apps.usos.pwr.edu.pl/developers/api/services/mailing/#check_message_status>`__
     -
     - administrator
   * - `check_messages_status <https://apps.usos.pwr.edu.pl/developers/api/services/mailing/#check_messages_status>`__
     -
     - administrator
   * - `send_simple_by_template <https://apps.usos.pwr.edu.pl/developers/api/services/mailing/#send_simple_by_template>`__
     -
     - administrator
   * - `send_simple_message <https://apps.usos.pwr.edu.pl/developers/api/services/mailing/#send_simple_message>`__
     -
     - administrator
   * - `send_simple_messages <https://apps.usos.pwr.edu.pl/developers/api/services/mailing/#send_simple_messages>`__
     -
     - administrator
   * - `system_status <https://apps.usos.pwr.edu.pl/developers/api/services/mailing/#system_status>`__
     -
     -

meetings
--------

.. list-table::
   :widths: 35 45 20
   :header-rows: 1

   * - Method
     - Function
     - Notes
   * - `accept_participant <https://apps.usos.pwr.edu.pl/developers/api/services/meetings/#accept_participant>`__
     -
     -
   * - `available_meetings <https://apps.usos.pwr.edu.pl/developers/api/services/meetings/#available_meetings>`__
     -
     -
   * - `cart <https://apps.usos.pwr.edu.pl/developers/api/services/meetings/#cart>`__
     -
     -
   * - `course_meetings <https://apps.usos.pwr.edu.pl/developers/api/services/meetings/#course_meetings>`__
     -
     -
   * - `courses_with_meetings <https://apps.usos.pwr.edu.pl/developers/api/services/meetings/#courses_with_meetings>`__
     -
     -
   * - `delete_note <https://apps.usos.pwr.edu.pl/developers/api/services/meetings/#delete_note>`__
     -
     -
   * - `generate_meeting_dates <https://apps.usos.pwr.edu.pl/developers/api/services/meetings/#generate_meeting_dates>`__
     -
     -
   * - `get_meeting_substantiations <https://apps.usos.pwr.edu.pl/developers/api/services/meetings/#get_meeting_substantiations>`__
     -
     -
   * - `get_note <https://apps.usos.pwr.edu.pl/developers/api/services/meetings/#get_note>`__
     -
     -
   * - `get_rejection_substantiations <https://apps.usos.pwr.edu.pl/developers/api/services/meetings/#get_rejection_substantiations>`__
     -
     -
   * - `lecturer <https://apps.usos.pwr.edu.pl/developers/api/services/meetings/#lecturer>`__
     -
     -
   * - `lecturer_meeting_dates <https://apps.usos.pwr.edu.pl/developers/api/services/meetings/#lecturer_meeting_dates>`__
     -
     -
   * - `meeting <https://apps.usos.pwr.edu.pl/developers/api/services/meetings/#meeting>`__
     -
     -
   * - `meeting_all_dates <https://apps.usos.pwr.edu.pl/developers/api/services/meetings/#meeting_all_dates>`__
     -
     -
   * - `meeting_date <https://apps.usos.pwr.edu.pl/developers/api/services/meetings/#meeting_date>`__
     -
     -
   * - `meeting_date_participants <https://apps.usos.pwr.edu.pl/developers/api/services/meetings/#meeting_date_participants>`__
     -
     -
   * - `meeting_dates <https://apps.usos.pwr.edu.pl/developers/api/services/meetings/#meeting_dates>`__
     -
     -
   * - `meetings <https://apps.usos.pwr.edu.pl/developers/api/services/meetings/#meetings>`__
     -
     -
   * - `note <https://apps.usos.pwr.edu.pl/developers/api/services/meetings/#note>`__
     -
     -
   * - `open_meeting_dates <https://apps.usos.pwr.edu.pl/developers/api/services/meetings/#open_meeting_dates>`__
     -
     -
   * - `participant <https://apps.usos.pwr.edu.pl/developers/api/services/meetings/#participant>`__
     -
     -
   * - `participants <https://apps.usos.pwr.edu.pl/developers/api/services/meetings/#participants>`__
     -
     -
   * - `put_note <https://apps.usos.pwr.edu.pl/developers/api/services/meetings/#put_note>`__
     -
     -
   * - `reject_participant <https://apps.usos.pwr.edu.pl/developers/api/services/meetings/#reject_participant>`__
     -
     -
   * - `search_meeting_dates <https://apps.usos.pwr.edu.pl/developers/api/services/meetings/#search_meeting_dates>`__
     -
     -
   * - `sign_off <https://apps.usos.pwr.edu.pl/developers/api/services/meetings/#sign_off>`__
     -
     -
   * - `sign_up <https://apps.usos.pwr.edu.pl/developers/api/services/meetings/#sign_up>`__
     -
     -
   * - `sign_up_non_usos_person <https://apps.usos.pwr.edu.pl/developers/api/services/meetings/#sign_up_non_usos_person>`__
     -
     -
   * - `sign_up_specific_user <https://apps.usos.pwr.edu.pl/developers/api/services/meetings/#sign_up_specific_user>`__
     -
     -
   * - `substantiation <https://apps.usos.pwr.edu.pl/developers/api/services/meetings/#substantiation>`__
     -
     -
   * - `user_calendar <https://apps.usos.pwr.edu.pl/developers/api/services/meetings/#user_calendar>`__
     -
     -

mobility
--------

.. list-table::
   :widths: 35 45 20
   :header-rows: 1

   * - Method
     - Function
     - Notes
   * - `approval <https://apps.usos.pwr.edu.pl/developers/api/services/mobility/#approval>`__
     -
     -
   * - `approve <https://apps.usos.pwr.edu.pl/developers/api/services/mobility/#approve>`__
     -
     -
   * - `cancel_approvals <https://apps.usos.pwr.edu.pl/developers/api/services/mobility/#cancel_approvals>`__
     -
     -
   * - `cancel_version <https://apps.usos.pwr.edu.pl/developers/api/services/mobility/#cancel_version>`__
     -
     -
   * - `change_reason <https://apps.usos.pwr.edu.pl/developers/api/services/mobility/#change_reason>`__
     -
     -
   * - `change_reasons <https://apps.usos.pwr.edu.pl/developers/api/services/mobility/#change_reasons>`__
     -
     -
   * - `component <https://apps.usos.pwr.edu.pl/developers/api/services/mobility/#component>`__
     -
     -
   * - `coordinator <https://apps.usos.pwr.edu.pl/developers/api/services/mobility/#coordinator>`__
     -
     -
   * - `create_cnr <https://apps.usos.pwr.edu.pl/developers/api/services/mobility/#create_cnr>`__
     -
     -
   * - `create_component <https://apps.usos.pwr.edu.pl/developers/api/services/mobility/#create_component>`__
     -
     -
   * - `create_draft <https://apps.usos.pwr.edu.pl/developers/api/services/mobility/#create_draft>`__
     -
     -
   * - `create_external_user <https://apps.usos.pwr.edu.pl/developers/api/services/mobility/#create_external_user>`__
     -
     -
   * - `create_la <https://apps.usos.pwr.edu.pl/developers/api/services/mobility/#create_la>`__
     -
     -
   * - `decision <https://apps.usos.pwr.edu.pl/developers/api/services/mobility/#decision>`__
     -
     -
   * - `decision_points <https://apps.usos.pwr.edu.pl/developers/api/services/mobility/#decision_points>`__
     -
     -
   * - `decisions_course <https://apps.usos.pwr.edu.pl/developers/api/services/mobility/#decisions_course>`__
     -
     -
   * - `delete_component <https://apps.usos.pwr.edu.pl/developers/api/services/mobility/#delete_component>`__
     -
     -
   * - `delete_decisions_course <https://apps.usos.pwr.edu.pl/developers/api/services/mobility/#delete_decisions_course>`__
     -
     -
   * - `delete_decisions_points <https://apps.usos.pwr.edu.pl/developers/api/services/mobility/#delete_decisions_points>`__
     -
     -
   * - `delete_external_course <https://apps.usos.pwr.edu.pl/developers/api/services/mobility/#delete_external_course>`__
     -
     -
   * - `delete_external_unit <https://apps.usos.pwr.edu.pl/developers/api/services/mobility/#delete_external_unit>`__
     -
     - 44 / 45
   * - `delete_la <https://apps.usos.pwr.edu.pl/developers/api/services/mobility/#delete_la>`__
     -
     -
   * - `delete_version <https://apps.usos.pwr.edu.pl/developers/api/services/mobility/#delete_version>`__
     -
     -
   * - `external_course <https://apps.usos.pwr.edu.pl/developers/api/services/mobility/#external_course>`__
     -
     -
   * - `external_course_unit <https://apps.usos.pwr.edu.pl/developers/api/services/mobility/#external_course_unit>`__
     -
     - 44 / 45
   * - `external_user <https://apps.usos.pwr.edu.pl/developers/api/services/mobility/#external_user>`__
     -
     -
   * - `fetch_pdf <https://apps.usos.pwr.edu.pl/developers/api/services/mobility/#fetch_pdf>`__
     -
     - beta, 40 / 45
   * - `institution <https://apps.usos.pwr.edu.pl/developers/api/services/mobility/#institution>`__
     -
     -
   * - `la <https://apps.usos.pwr.edu.pl/developers/api/services/mobility/#la>`__
     -
     -
   * - `la_to_decision <https://apps.usos.pwr.edu.pl/developers/api/services/mobility/#la_to_decision>`__
     -
     -
   * - `la_version <https://apps.usos.pwr.edu.pl/developers/api/services/mobility/#la_version>`__
     -
     -
   * - `language <https://apps.usos.pwr.edu.pl/developers/api/services/mobility/#language>`__
     -
     - 44 / 45
   * - `languages_index <https://apps.usos.pwr.edu.pl/developers/api/services/mobility/#languages_index>`__
     -
     - 44 / 45
   * - `mobility <https://apps.usos.pwr.edu.pl/developers/api/services/mobility/#mobility>`__
     -
     -
   * - `points_type <https://apps.usos.pwr.edu.pl/developers/api/services/mobility/#points_type>`__
     -
     -
   * - `points_type_index <https://apps.usos.pwr.edu.pl/developers/api/services/mobility/#points_type_index>`__
     -
     -
   * - `search_course <https://apps.usos.pwr.edu.pl/developers/api/services/mobility/#search_course>`__
     -
     -
   * - `student <https://apps.usos.pwr.edu.pl/developers/api/services/mobility/#student>`__
     -
     -
   * - `update_component <https://apps.usos.pwr.edu.pl/developers/api/services/mobility/#update_component>`__
     -
     -
   * - `update_decision <https://apps.usos.pwr.edu.pl/developers/api/services/mobility/#update_decision>`__
     -
     -
   * - `update_decision_course <https://apps.usos.pwr.edu.pl/developers/api/services/mobility/#update_decision_course>`__
     -
     -
   * - `update_decision_points <https://apps.usos.pwr.edu.pl/developers/api/services/mobility/#update_decision_points>`__
     -
     -
   * - `update_external_course <https://apps.usos.pwr.edu.pl/developers/api/services/mobility/#update_external_course>`__
     -
     -
   * - `update_external_unit <https://apps.usos.pwr.edu.pl/developers/api/services/mobility/#update_external_unit>`__
     -
     - 44 / 45
   * - `update_external_user <https://apps.usos.pwr.edu.pl/developers/api/services/mobility/#update_external_user>`__
     -
     -
   * - `update_la <https://apps.usos.pwr.edu.pl/developers/api/services/mobility/#update_la>`__
     -
     -
   * - `update_la_status <https://apps.usos.pwr.edu.pl/developers/api/services/mobility/#update_la_status>`__
     -
     -
   * - `update_mobility <https://apps.usos.pwr.edu.pl/developers/api/services/mobility/#update_mobility>`__
     -
     -
   * - `update_status <https://apps.usos.pwr.edu.pl/developers/api/services/mobility/#update_status>`__
     -
     - administrator

news
----

.. list-table::
   :widths: 35 45 20
   :header-rows: 1

   * - Method
     - Function
     - Notes
   * - `article <https://apps.usos.pwr.edu.pl/developers/api/services/news/#article>`__
     -
     - beta
   * - `articles <https://apps.usos.pwr.edu.pl/developers/api/services/news/#articles>`__
     -
     - beta
   * - `category_index <https://apps.usos.pwr.edu.pl/developers/api/services/news/#category_index>`__
     -
     - beta
   * - `search <https://apps.usos.pwr.edu.pl/developers/api/services/news/#search>`__
     -
     - beta

oauth
-----

.. list-table::
   :widths: 35 45 20
   :header-rows: 1

   * - Method
     - Function
     - Notes
   * - `access_token <https://apps.usos.pwr.edu.pl/developers/api/services/oauth/#access_token>`__
     - ``authorize``
     -
   * - `authorize <https://apps.usos.pwr.edu.pl/developers/api/services/oauth/#authorize>`__
     - ``get_authorization_url``
     -
   * - `proxy <https://apps.usos.pwr.edu.pl/developers/api/services/oauth/#proxy>`__
     -
     -
   * - `request_token <https://apps.usos.pwr.edu.pl/developers/api/services/oauth/#request_token>`__
     - ``get_authorization_url``
     -
   * - `revoke_consumer_key <https://apps.usos.pwr.edu.pl/developers/api/services/oauth/#revoke_consumer_key>`__
     -
     -
   * - `revoke_token <https://apps.usos.pwr.edu.pl/developers/api/services/oauth/#revoke_token>`__
     - ``connection.auth_manager.logout``
     -

oauth2
------

.. list-table::
   :widths: 35 45 20
   :header-rows: 1

   * - Method
     - Function
     - Notes
   * - `impersonated_token <https://apps.usos.pwr.edu.pl/developers/api/services/oauth2/#impersonated_token>`__
     -
     - administrator, beta

payments
--------

.. list-table::
   :widths: 35 45 20
   :header-rows: 1

   * - Method
     - Function
     - Notes
   * - `choose_installment_plan <https://apps.usos.pwr.edu.pl/developers/api/services/payments/#choose_installment_plan>`__
     -
     -
   * - `installment <https://apps.usos.pwr.edu.pl/developers/api/services/payments/#installment>`__
     -
     -
   * - `installment_plan <https://apps.usos.pwr.edu.pl/developers/api/services/payments/#installment_plan>`__
     -
     -
   * - `payment <https://apps.usos.pwr.edu.pl/developers/api/services/payments/#payment>`__
     -
     -
   * - `remittance <https://apps.usos.pwr.edu.pl/developers/api/services/payments/#remittance>`__
     -
     -
   * - `user_accounts <https://apps.usos.pwr.edu.pl/developers/api/services/payments/#user_accounts>`__
     -
     -
   * - `user_payments <https://apps.usos.pwr.edu.pl/developers/api/services/payments/#user_payments>`__
     -
     -
   * - `user_remittances <https://apps.usos.pwr.edu.pl/developers/api/services/payments/#user_remittances>`__
     -
     -

phones
------

.. list-table::
   :widths: 35 45 20
   :header-rows: 1

   * - Method
     - Function
     - Notes
   * - `phone_number <https://apps.usos.pwr.edu.pl/developers/api/services/phones/#phone_number>`__
     -
     - beta
   * - `phone_type <https://apps.usos.pwr.edu.pl/developers/api/services/phones/#phone_type>`__
     -
     - beta
   * - `replace <https://apps.usos.pwr.edu.pl/developers/api/services/phones/#replace>`__
     -
     - administrator, beta
   * - `select <https://apps.usos.pwr.edu.pl/developers/api/services/phones/#select>`__
     -
     - administrator, beta

photos
------

.. list-table::
   :widths: 35 45 20
   :header-rows: 1

   * - Method
     - Function
     - Notes
   * - `can_see_photo <https://apps.usos.pwr.edu.pl/developers/api/services/photos/#can_see_photo>`__
     -
     - beta
   * - `delete_photo <https://apps.usos.pwr.edu.pl/developers/api/services/photos/#delete_photo>`__
     -
     - administrator, beta
   * - `my_photo_visibility <https://apps.usos.pwr.edu.pl/developers/api/services/photos/#my_photo_visibility>`__
     -
     -
   * - `photo <https://apps.usos.pwr.edu.pl/developers/api/services/photos/#photo>`__
     -
     - beta
   * - `settings <https://apps.usos.pwr.edu.pl/developers/api/services/photos/#settings>`__
     -
     - administrator, beta
   * - `update_photo <https://apps.usos.pwr.edu.pl/developers/api/services/photos/#update_photo>`__
     -
     - administrator, beta

pit
---

.. list-table::
   :widths: 35 45 20
   :header-rows: 1

   * - Method
     - Function
     - Notes
   * - `fetch_pdf <https://apps.usos.pwr.edu.pl/developers/api/services/pit/#fetch_pdf>`__
     -
     - administrator, beta
   * - `pit <https://apps.usos.pwr.edu.pl/developers/api/services/pit/#pit>`__
     -
     - administrator, beta
   * - `user <https://apps.usos.pwr.edu.pl/developers/api/services/pit/#user>`__
     -
     - administrator, beta

plctests
--------

.. list-table::
   :widths: 35 45 20
   :header-rows: 1

   * - Method
     - Function
     - Notes
   * - `test <https://apps.usos.pwr.edu.pl/developers/api/services/plctests/#test>`__
     -
     - beta
   * - `test_result <https://apps.usos.pwr.edu.pl/developers/api/services/plctests/#test_result>`__
     -
     - beta
   * - `tests_index <https://apps.usos.pwr.edu.pl/developers/api/services/plctests/#tests_index>`__
     -
     - beta
   * - `update_result <https://apps.usos.pwr.edu.pl/developers/api/services/plctests/#update_result>`__
     -
     - administrator, beta
   * - `update_results <https://apps.usos.pwr.edu.pl/developers/api/services/plctests/#update_results>`__
     -
     - administrator, beta
   * - `user <https://apps.usos.pwr.edu.pl/developers/api/services/plctests/#user>`__
     -
     - beta

prgroups
--------

.. list-table::
   :widths: 35 45 20
   :header-rows: 1

   * - Method
     - Function
     - Notes
   * - `admin <https://apps.usos.pwr.edu.pl/developers/api/services/prgroups/#admin>`__
     -
     - beta
   * - `auto_assign_users <https://apps.usos.pwr.edu.pl/developers/api/services/prgroups/#auto_assign_users>`__
     -
     - administrator, beta
   * - `create_descriptor <https://apps.usos.pwr.edu.pl/developers/api/services/prgroups/#create_descriptor>`__
     -
     - administrator, beta
   * - `delete_descriptors <https://apps.usos.pwr.edu.pl/developers/api/services/prgroups/#delete_descriptors>`__
     -
     - administrator, beta
   * - `descriptor <https://apps.usos.pwr.edu.pl/developers/api/services/prgroups/#descriptor>`__
     -
     - administrator, beta
   * - `descriptors <https://apps.usos.pwr.edu.pl/developers/api/services/prgroups/#descriptors>`__
     -
     - administrator, beta
   * - `descriptors_all <https://apps.usos.pwr.edu.pl/developers/api/services/prgroups/#descriptors_all>`__
     -
     - administrator, beta
   * - `primary_group <https://apps.usos.pwr.edu.pl/developers/api/services/prgroups/#primary_group>`__
     -
     - beta
   * - `primary_groups <https://apps.usos.pwr.edu.pl/developers/api/services/prgroups/#primary_groups>`__
     -
     - beta
   * - `schema <https://apps.usos.pwr.edu.pl/developers/api/services/prgroups/#schema>`__
     -
     - administrator, beta
   * - `update_descriptor <https://apps.usos.pwr.edu.pl/developers/api/services/prgroups/#update_descriptor>`__
     -
     - administrator, beta
   * - `update_user <https://apps.usos.pwr.edu.pl/developers/api/services/prgroups/#update_user>`__
     -
     - administrator, beta
   * - `user <https://apps.usos.pwr.edu.pl/developers/api/services/prgroups/#user>`__
     -
     - beta

progs
-----

.. list-table::
   :widths: 35 45 20
   :header-rows: 1

   * - Method
     - Function
     - Notes
   * - `programme <https://apps.usos.pwr.edu.pl/developers/api/services/progs/#programme>`__
     -
     -
   * - `programmes <https://apps.usos.pwr.edu.pl/developers/api/services/progs/#programmes>`__
     -
     -
   * - `search <https://apps.usos.pwr.edu.pl/developers/api/services/progs/#search>`__
     -
     -
   * - `search_history_affect <https://apps.usos.pwr.edu.pl/developers/api/services/progs/#search_history_affect>`__
     -
     -
   * - `stage <https://apps.usos.pwr.edu.pl/developers/api/services/progs/#stage>`__
     -
     -
   * - `student <https://apps.usos.pwr.edu.pl/developers/api/services/progs/#student>`__
     - ``programme_service.get_student_programmes``
     -
   * - `student_programme <https://apps.usos.pwr.edu.pl/developers/api/services/progs/#student_programme>`__
     -
     -
   * - `student_programmes <https://apps.usos.pwr.edu.pl/developers/api/services/progs/#student_programmes>`__
     -
     -

pwr_diploma
-----------

.. list-table::
   :widths: 35 45 20
   :header-rows: 1

   * - Method
     - Function
     - Notes
   * - `student_data_test <https://apps.usos.pwr.edu.pl/developers/api/services/pwr_diploma/#student_data_test>`__
     -
     - administrator, 1 / 45

registrations
-------------

.. list-table::
   :widths: 35 45 20
   :header-rows: 1

   * - Method
     - Function
     - Notes
   * - `course_registration_rounds <https://apps.usos.pwr.edu.pl/developers/api/services/registrations/#course_registration_rounds>`__
     -
     -
   * - `courses_cart <https://apps.usos.pwr.edu.pl/developers/api/services/registrations/#courses_cart>`__
     - ``registration_service.get_courses_cart``
     -
   * - `faculty_registrations <https://apps.usos.pwr.edu.pl/developers/api/services/registrations/#faculty_registrations>`__
     -
     -
   * - `faculty_token_registrations <https://apps.usos.pwr.edu.pl/developers/api/services/registrations/#faculty_token_registrations>`__
     -
     -
   * - `ranking <https://apps.usos.pwr.edu.pl/developers/api/services/registrations/#ranking>`__
     -
     -
   * - `register <https://apps.usos.pwr.edu.pl/developers/api/services/registrations/#register>`__
     - ``registration_service.register_to_course``
     -
   * - `registration <https://apps.usos.pwr.edu.pl/developers/api/services/registrations/#registration>`__
     - ``registration_service.get_registration``
     -
   * - `registration_course <https://apps.usos.pwr.edu.pl/developers/api/services/registrations/#registration_course>`__
     -
     -
   * - `registration_round <https://apps.usos.pwr.edu.pl/developers/api/services/registrations/#registration_round>`__
     -
     -
   * - `registration_round_courses <https://apps.usos.pwr.edu.pl/developers/api/services/registrations/#registration_round_courses>`__
     -
     -
   * - `search_rounds <https://apps.usos.pwr.edu.pl/developers/api/services/registrations/#search_rounds>`__
     -
     -
   * - `search_token_rounds <https://apps.usos.pwr.edu.pl/developers/api/services/registrations/#search_token_rounds>`__
     -
     -
   * - `token_registration <https://apps.usos.pwr.edu.pl/developers/api/services/registrations/#token_registration>`__
     -
     -
   * - `token_registration_course <https://apps.usos.pwr.edu.pl/developers/api/services/registrations/#token_registration_course>`__
     -
     -
   * - `token_registration_round <https://apps.usos.pwr.edu.pl/developers/api/services/registrations/#token_registration_round>`__
     -
     -
   * - `unregister <https://apps.usos.pwr.edu.pl/developers/api/services/registrations/#unregister>`__
     -
     -
   * - `user_registrations <https://apps.usos.pwr.edu.pl/developers/api/services/registrations/#user_registrations>`__
     - ``registration_service.get_user_registrations``
     -
   * - `user_token_registrations <https://apps.usos.pwr.edu.pl/developers/api/services/registrations/#user_token_registrations>`__
     -
     -

slips
-----

.. list-table::
   :widths: 35 45 20
   :header-rows: 1

   * - Method
     - Function
     - Notes
   * - `add_question <https://apps.usos.pwr.edu.pl/developers/api/services/slips/#add_question>`__
     -
     - beta
   * - `create_template <https://apps.usos.pwr.edu.pl/developers/api/services/slips/#create_template>`__
     -
     - beta
   * - `delete_question <https://apps.usos.pwr.edu.pl/developers/api/services/slips/#delete_question>`__
     -
     - beta
   * - `delete_slip <https://apps.usos.pwr.edu.pl/developers/api/services/slips/#delete_slip>`__
     -
     - beta
   * - `delete_template <https://apps.usos.pwr.edu.pl/developers/api/services/slips/#delete_template>`__
     -
     - beta
   * - `issue_slip <https://apps.usos.pwr.edu.pl/developers/api/services/slips/#issue_slip>`__
     -
     - beta
   * - `question <https://apps.usos.pwr.edu.pl/developers/api/services/slips/#question>`__
     -
     - beta
   * - `questions <https://apps.usos.pwr.edu.pl/developers/api/services/slips/#questions>`__
     -
     - beta
   * - `search_answerer <https://apps.usos.pwr.edu.pl/developers/api/services/slips/#search_answerer>`__
     -
     - beta
   * - `search_issuer <https://apps.usos.pwr.edu.pl/developers/api/services/slips/#search_issuer>`__
     -
     - beta
   * - `search_slips <https://apps.usos.pwr.edu.pl/developers/api/services/slips/#search_slips>`__
     -
     - beta
   * - `search_templates <https://apps.usos.pwr.edu.pl/developers/api/services/slips/#search_templates>`__
     -
     - beta
   * - `slip <https://apps.usos.pwr.edu.pl/developers/api/services/slips/#slip>`__
     -
     - beta
   * - `slipquestion <https://apps.usos.pwr.edu.pl/developers/api/services/slips/#slipquestion>`__
     -
     - beta
   * - `slipquestions <https://apps.usos.pwr.edu.pl/developers/api/services/slips/#slipquestions>`__
     -
     - beta
   * - `slips <https://apps.usos.pwr.edu.pl/developers/api/services/slips/#slips>`__
     -
     - beta
   * - `template <https://apps.usos.pwr.edu.pl/developers/api/services/slips/#template>`__
     -
     - beta
   * - `templates <https://apps.usos.pwr.edu.pl/developers/api/services/slips/#templates>`__
     -
     - beta
   * - `to_be_answered <https://apps.usos.pwr.edu.pl/developers/api/services/slips/#to_be_answered>`__
     -
     - beta
   * - `trigger <https://apps.usos.pwr.edu.pl/developers/api/services/slips/#trigger>`__
     -
     - beta
   * - `trigger_index <https://apps.usos.pwr.edu.pl/developers/api/services/slips/#trigger_index>`__
     -
     - beta
   * - `triggers <https://apps.usos.pwr.edu.pl/developers/api/services/slips/#triggers>`__
     -
     - beta
   * - `update_question <https://apps.usos.pwr.edu.pl/developers/api/services/slips/#update_question>`__
     -
     - beta
   * - `update_slip <https://apps.usos.pwr.edu.pl/developers/api/services/slips/#update_slip>`__
     -
     - beta
   * - `update_slipquestion <https://apps.usos.pwr.edu.pl/developers/api/services/slips/#update_slipquestion>`__
     -
     - beta
   * - `update_template <https://apps.usos.pwr.edu.pl/developers/api/services/slips/#update_template>`__
     -
     - beta
   * - `user_roles <https://apps.usos.pwr.edu.pl/developers/api/services/slips/#user_roles>`__
     -
     - beta

statements
----------

.. list-table::
   :widths: 35 45 20
   :header-rows: 1

   * - Method
     - Function
     - Notes
   * - `awaiting_statements <https://apps.usos.pwr.edu.pl/developers/api/services/statements/#awaiting_statements>`__
     -
     - administrator
   * - `statement <https://apps.usos.pwr.edu.pl/developers/api/services/statements/#statement>`__
     -
     - administrator
   * - `statement_declaration <https://apps.usos.pwr.edu.pl/developers/api/services/statements/#statement_declaration>`__
     -
     - administrator
   * - `statement_declarations <https://apps.usos.pwr.edu.pl/developers/api/services/statements/#statement_declarations>`__
     -
     - administrator
   * - `statements <https://apps.usos.pwr.edu.pl/developers/api/services/statements/#statements>`__
     -
     - administrator
   * - `user_statements <https://apps.usos.pwr.edu.pl/developers/api/services/statements/#user_statements>`__
     -
     - administrator
   * - `user_status <https://apps.usos.pwr.edu.pl/developers/api/services/statements/#user_status>`__
     -
     - administrator

surveys
-------

.. list-table::
   :widths: 35 45 20
   :header-rows: 1

   * - Method
     - Function
     - Notes
   * - `fill_out <https://apps.usos.pwr.edu.pl/developers/api/services/surveys/#fill_out>`__
     -
     - deprecated
   * - `fill_out2 <https://apps.usos.pwr.edu.pl/developers/api/services/surveys/#fill_out2>`__
     -
     - beta
   * - `survey <https://apps.usos.pwr.edu.pl/developers/api/services/surveys/#survey>`__
     -
     - deprecated
   * - `survey2 <https://apps.usos.pwr.edu.pl/developers/api/services/surveys/#survey2>`__
     -
     - beta
   * - `surveys <https://apps.usos.pwr.edu.pl/developers/api/services/surveys/#surveys>`__
     -
     - deprecated
   * - `surveys2 <https://apps.usos.pwr.edu.pl/developers/api/services/surveys/#surveys2>`__
     -
     - beta
   * - `surveys_about_me <https://apps.usos.pwr.edu.pl/developers/api/services/surveys/#surveys_about_me>`__
     -
     - deprecated
   * - `surveys_about_me2 <https://apps.usos.pwr.edu.pl/developers/api/services/surveys/#surveys_about_me2>`__
     -
     - beta
   * - `surveys_to_fill <https://apps.usos.pwr.edu.pl/developers/api/services/surveys/#surveys_to_fill>`__
     -
     - deprecated
   * - `surveys_to_fill2 <https://apps.usos.pwr.edu.pl/developers/api/services/surveys/#surveys_to_fill2>`__
     -
     - beta

terms
-----

.. list-table::
   :widths: 35 45 20
   :header-rows: 1

   * - Method
     - Function
     - Notes
   * - `search <https://apps.usos.pwr.edu.pl/developers/api/services/terms/#search>`__
     -
     - beta
   * - `term <https://apps.usos.pwr.edu.pl/developers/api/services/terms/#term>`__
     - ``term_service.get_term``
     -
   * - `terms <https://apps.usos.pwr.edu.pl/developers/api/services/terms/#terms>`__
     - ``term_service.get_terms``
     -
   * - `terms_index <https://apps.usos.pwr.edu.pl/developers/api/services/terms/#terms_index>`__
     -
     -

theses
------

.. list-table::
   :widths: 35 45 20
   :header-rows: 1

   * - Method
     - Function
     - Notes
   * - `authorship_preference <https://apps.usos.pwr.edu.pl/developers/api/services/theses/#authorship_preference>`__
     -
     - administrator
   * - `exam_report <https://apps.usos.pwr.edu.pl/developers/api/services/theses/#exam_report>`__
     -
     - beta
   * - `exam_reports <https://apps.usos.pwr.edu.pl/developers/api/services/theses/#exam_reports>`__
     -
     - beta
   * - `search <https://apps.usos.pwr.edu.pl/developers/api/services/theses/#search>`__
     -
     -
   * - `search_history_affect <https://apps.usos.pwr.edu.pl/developers/api/services/theses/#search_history_affect>`__
     -
     -
   * - `sign_report <https://apps.usos.pwr.edu.pl/developers/api/services/theses/#sign_report>`__
     -
     - beta
   * - `signable_reports <https://apps.usos.pwr.edu.pl/developers/api/services/theses/#signable_reports>`__
     -
     - beta
   * - `theses <https://apps.usos.pwr.edu.pl/developers/api/services/theses/#theses>`__
     -
     -
   * - `thesis <https://apps.usos.pwr.edu.pl/developers/api/services/theses/#thesis>`__
     -
     -
   * - `user <https://apps.usos.pwr.edu.pl/developers/api/services/theses/#user>`__
     -
     -
   * - `users <https://apps.usos.pwr.edu.pl/developers/api/services/theses/#users>`__
     -
     -

tt
--

.. list-table::
   :widths: 35 45 20
   :header-rows: 1

   * - Method
     - Function
     - Notes
   * - `classgroup <https://apps.usos.pwr.edu.pl/developers/api/services/tt/#classgroup>`__
     -
     -
   * - `classgroup_dates <https://apps.usos.pwr.edu.pl/developers/api/services/tt/#classgroup_dates>`__
     -
     -
   * - `classgroup_dates2 <https://apps.usos.pwr.edu.pl/developers/api/services/tt/#classgroup_dates2>`__
     -
     -
   * - `classgroups <https://apps.usos.pwr.edu.pl/developers/api/services/tt/#classgroups>`__
     -
     -
   * - `course_edition <https://apps.usos.pwr.edu.pl/developers/api/services/tt/#course_edition>`__
     -
     -
   * - `course_editions <https://apps.usos.pwr.edu.pl/developers/api/services/tt/#course_editions>`__
     -
     -
   * - `room <https://apps.usos.pwr.edu.pl/developers/api/services/tt/#room>`__
     -
     -
   * - `staff <https://apps.usos.pwr.edu.pl/developers/api/services/tt/#staff>`__
     -
     -
   * - `student <https://apps.usos.pwr.edu.pl/developers/api/services/tt/#student>`__
     -
     -
   * - `upcoming_ical <https://apps.usos.pwr.edu.pl/developers/api/services/tt/#upcoming_ical>`__
     -
     -
   * - `upcoming_share <https://apps.usos.pwr.edu.pl/developers/api/services/tt/#upcoming_share>`__
     -
     -
   * - `user <https://apps.usos.pwr.edu.pl/developers/api/services/tt/#user>`__
     -
     -

uprefs
------

.. list-table::
   :widths: 35 45 20
   :header-rows: 1

   * - Method
     - Function
     - Notes
   * - `change_preference <https://apps.usos.pwr.edu.pl/developers/api/services/uprefs/#change_preference>`__
     -
     -
   * - `preference <https://apps.usos.pwr.edu.pl/developers/api/services/uprefs/#preference>`__
     -
     -
   * - `preferences <https://apps.usos.pwr.edu.pl/developers/api/services/uprefs/#preferences>`__
     -
     -
   * - `values <https://apps.usos.pwr.edu.pl/developers/api/services/uprefs/#values>`__
     -
     - administrator

users
-----

.. list-table::
   :widths: 35 45 20
   :header-rows: 1

   * - Method
     - Function
     - Notes
   * - `change <https://apps.usos.pwr.edu.pl/developers/api/services/users/#change>`__
     -
     - beta
   * - `employment_functions <https://apps.usos.pwr.edu.pl/developers/api/services/users/#employment_functions>`__
     -
     -
   * - `employment_group <https://apps.usos.pwr.edu.pl/developers/api/services/users/#employment_group>`__
     -
     -
   * - `employment_groups_index <https://apps.usos.pwr.edu.pl/developers/api/services/users/#employment_groups_index>`__
     -
     -
   * - `employment_positions <https://apps.usos.pwr.edu.pl/developers/api/services/users/#employment_positions>`__
     -
     -
   * - `pesel <https://apps.usos.pwr.edu.pl/developers/api/services/users/#pesel>`__
     -
     - administrator
   * - `photo <https://apps.usos.pwr.edu.pl/developers/api/services/users/#photo>`__
     -
     - deprecated
   * - `position <https://apps.usos.pwr.edu.pl/developers/api/services/users/#position>`__
     -
     -
   * - `search <https://apps.usos.pwr.edu.pl/developers/api/services/users/#search>`__
     -
     - deprecated
   * - `search2 <https://apps.usos.pwr.edu.pl/developers/api/services/users/#search2>`__
     -
     -
   * - `search_by_email <https://apps.usos.pwr.edu.pl/developers/api/services/users/#search_by_email>`__
     -
     - administrator
   * - `search_current_students <https://apps.usos.pwr.edu.pl/developers/api/services/users/#search_current_students>`__
     -
     - deprecated
   * - `search_current_teachers <https://apps.usos.pwr.edu.pl/developers/api/services/users/#search_current_teachers>`__
     -
     - deprecated
   * - `search_history_affect <https://apps.usos.pwr.edu.pl/developers/api/services/users/#search_history_affect>`__
     -
     -
   * - `search_staff <https://apps.usos.pwr.edu.pl/developers/api/services/users/#search_staff>`__
     -
     - deprecated
   * - `search_students <https://apps.usos.pwr.edu.pl/developers/api/services/users/#search_students>`__
     -
     - deprecated
   * - `staff_index <https://apps.usos.pwr.edu.pl/developers/api/services/users/#staff_index>`__
     -
     -
   * - `student_index <https://apps.usos.pwr.edu.pl/developers/api/services/users/#student_index>`__
     -
     -
   * - `student_programmes <https://apps.usos.pwr.edu.pl/developers/api/services/users/#student_programmes>`__
     -
     - deprecated
   * - `user <https://apps.usos.pwr.edu.pl/developers/api/services/users/#user>`__
     - ``user_service.get_user``
     -
   * - `user2 <https://apps.usos.pwr.edu.pl/developers/api/services/users/#user2>`__
     -
     -
   * - `users <https://apps.usos.pwr.edu.pl/developers/api/services/users/#users>`__
     -
     -
