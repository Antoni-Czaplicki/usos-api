Examples
========

Each example runs inside ``async with USOSClient(...) as client:``. The scopes it needs are in parentheses. IDs come
from Wrocław Tech.

Timetable
---------

The next seven days of the signed-in user (``studies``):

.. code-block:: python

   for activity in await client.timetable_service.get_user_timetable():
       print(activity.start_time, activity.end_time, activity.name.pl)

One request returns at most seven days. For a longer period, move ``start``:

.. code-block:: python

   first = date(2026, 10, 1)
   for week in range(4):
       start = first + timedelta(weeks=week)
       activities = await client.timetable_service.get_user_timetable(start=start)

The same as a file for a calendar application:

.. code-block:: python

   user = await client.user_service.get_user()
   calendar = await client.timetable_service.get_calendar_file(user.id, "pl")
   Path("timetable.ics").write_bytes(calendar)

Grades
------

What was added or changed in the last month (``grades``):

.. code-block:: python

   for grade in await client.grade_service.get_latest_grades(
       days=30, fields=["value_symbol", "course_edition[course_id|course_name]"]
   ):
       print(grade.course_edition.course_name.pl, grade.value_symbol)

The weighted average of all final grades (``studies``, ``grades``). The helper joins the grades with the ECTS points of
the courses:

.. code-block:: python

   grades = await client.helper.get_user_end_grades_with_weights()
   counted = [g for g in grades if g.value and g.weight and g.counts_into_average]
   average = sum(g.value * g.weight for g in counted) / sum(g.weight for g in counted)

Universities have their own rules for the average, so the result can differ from the one in USOSweb.

To be told about new grades instead of asking for them, see :ref:`notifications`.

Course tests
------------

The points from the tests of this term (``crstests``):

.. code-block:: python

   for test in await client.course_test_service.get_student_tests():
       root = await client.course_test_service.get_node(
           test.root.id, fields=["name", "subnodes_deep[id|name|type]"]
       )
       tasks = [node.id for node in root.subnodes_deep or [] if node.type == "task"]
       if tasks:
           for result in await client.course_test_service.get_points_of_nodes(tasks):
               print(root.name.pl, result.points)

Exams
-----

The exams of the user (``studies``). Always name the fields here: some
of the default ones are only for administrators, and the server refuses the whole request.

.. code-block:: python

   exams = await client.exam_service.get_student_exams(
       fields=["id", "name", "groups[number]"]
   )

Payments
--------

What the user has to pay (``payments``):

.. code-block:: python

   for payment in await client.payment_service.get_user_payments():
       print(payment.payment_deadline, payment.total_amount)

Academic calendar
-----------------

Breaks, holidays and exam sessions of the coming month. No sign-in is needed. The first argument is the ID of a faculty
or of the whole university:

.. code-block:: python

   today = date.today()
   for event in await client.calendar_service.search_events(
       "PWR", today, today + timedelta(days=30)
   ):
       print(event.start_date, event.name.pl)

E-mails
-------

Send a message in USOSmail in the name of the user (``mailclient``). This sends it at once:

.. code-block:: python

   await client.mail_service.create_and_send_message(
       "Notes", "The notes from Monday are in the usual place.", user_ids=["123456"]
   )

With an attachment there are four steps:

.. code-block:: python

   mail = client.mail_service
   message_id = await mail.create_message("Notes", content="The notes from Monday.")
   await mail.add_attachment(message_id, Path("notes.pdf").read_bytes(), "notes.pdf")
   await mail.update_recipients_group(message_id, user_ids=["123456"])
   await mail.send_message(message_id)

.. _notifications:

Notifications
-------------

USOS can call your server when a grade or a test result appears or changes. You subscribe once for the whole
application, without the token of a user:

.. code-block:: python

   await client.notification_service.subscribe(
       "grades/grade", "https://app.example/usos/events", verify_token="a random text"
   )

USOS first checks the address: it sends a request with the parameter ``hub.challenge``, and your server has to answer
with its value and nothing else. After that you get events about the users for whom you hold a valid token with the right
scope, here ``grades``. That is why such an application needs ``offline_access``.

The format of the events is described in the
`reference of the events module <https://apps.usos.pwr.edu.pl/developers/api/services/events/>`_.
