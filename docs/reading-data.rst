Reading data
============

The functions are grouped by topic: ``client.grade_service``, ``client.timetable_service`` and
:doc:`33 others <api/services/index>`. They return objects with typed fields, so an editor can suggest their names.

Choosing fields
---------------

USOS API sends only the fields you ask for. Without ``fields`` you get a short default set, and everything else is
``None``.

.. code-block:: python

   course = await client.course_service.get_course("MAT001410W5")
   course.description  # None, because nobody asked for it

   course = await client.course_service.get_course(
       "MAT001410W5", fields=["id", "name", "description", "lang_id"]
   )

Square brackets choose the fields of an object inside another one:

.. code-block:: python

   grades = await client.grade_service.get_latest_grades(
       days=30, fields=["value_symbol", "course_edition[course_id|course_name]"]
   )

The same can be written as text, the way the USOS documentation does it:
``"value_symbol|course_edition[course_id|course_name]"``.

A field can also be ``None`` because the user may not see it or the university does not fill it in.

Names in two languages
----------------------

Names and descriptions have a Polish and an English version, ``name.pl`` and ``name.en``. Universities often leave the
English one empty:

.. code-block:: python

   for event in await client.calendar_service.search_events(
       "PWR", date(2026, 12, 20), date(2027, 1, 10)
   ):
       print(event.name.en or event.name.pl)

Dates
-----

Dates are ``date`` and ``datetime`` objects. They have no time zone, because USOS sends Polish local time. If you
compare them with other times, add it: ``start.replace(tzinfo=ZoneInfo("Europe/Warsaw"))``.

Search results
--------------

Search functions return one page at a time. ``next_page`` says whether there is more:

.. code-block:: python

   start = 0
   while True:
       page = await client.course_service.search_courses(
           "pl", query="Fizyka", num=20, start=start, fields=["id", "name"]
       )
       for course in page.items:
           print(course.id, course.name.pl)
       if not page.next_page:
           break
       start += 20

Several objects at once
-----------------------

If you have a list of IDs, use the plural function. It sends one request instead of many:

.. code-block:: python

   courses = await client.course_service.get_courses(["MAT001410W5", "MAT001410C3"])

Files
-----

Photos, calendars and PDFs come as ``bytes``:

.. code-block:: python

   photo = await client.user_service.get_photo()
   Path("photo.jpg").write_bytes(photo)

Any other method
----------------

:doc:`coverage` lists the methods of the USOS API and their functions. A method without one can be called by name. The
answer is then plain dictionaries and lists:

.. code-block:: python

   course = await client.call(
       "courses/course", course_id="MAT001410W5", fields=["id", "name"]
   )
   course["name"]["pl"]

``client.download()`` does the same for methods that answer with a file. The parameters are described in the
`reference of the USOS API <https://apps.usos.pwr.edu.pl/developers/api/>`_.
