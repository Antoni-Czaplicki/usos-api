Getting Started with USOS API
=============================

This page will guide you through the installation and basic usage of the USOS API package.

Installation
------------

The USOS API package can be installed using pip:

.. code-block:: bash

   pip install usos-api

Setting Up
----------

Before you can use the USOS API, you need to set up your API keys. These can be obtained from the USOS API website.
Remember that you need separate keys for each of the USOS servers you want to access. You can find the list of available servers `here <https://apps.usos.edu.pl/developers/api/definitions/installations/>`_.

Preferred way of storing your API keys is to use environment variables. You can use the ``python-dotenv`` package to load them from a `.env` file. Here's an example of how to do it:

.. code-block:: python

   import os
   from dotenv import load_dotenv

   load_dotenv()

   api_base_address = os.environ.get("USOS_API_BASE_ADDRESS")
   consumer_key = os.environ.get("USOS_CONSUMER_KEY")
   consumer_secret = os.environ.get("USOS_CONSUMER_SECRET")

Technical info
--------------

The USOS API is asynchronous (using ``asyncio``) and works using
coroutines. All the code presented in this documentation needs to be placed
inside a coroutine block (except imports, obviously).

A sample coroutine block looks as follows:

.. code-block:: python

    import asyncio

    async def main():
        ...  # asynchronous code goes here

    if __name__ == "__main__":
        asyncio.run(main())

Authentication
--------------

The USOS API uses OAuth 1.0a for authentication. The ``USOSClient`` class provides a method to authenticate with the USOS API. Here's an example of how to do it:

.. code-block:: python

   from usos_api.client import USOSClient

   async with USOSClient(api_base_address, consumer_key, consumer_secret) as client:
       print(await client.get_authorization_url()) # Open this URL in your browser, by default no callback URL is needed and you can just copy the PIN from the page you are redirected to
       verifier = input("Enter the PIN: ")
       await client.authorize(verifier)

Basic Usage
-----------

Here's a basic example of how to use the USOS API to fetch user data:

.. code-block:: python

   from usos_api.client import USOSClient

   async with USOSClient(api_base_address, consumer_key, consumer_secret) as client:
       client.load_access_token("access_token", "access_token_secret")
       user = await client.user_service.get_user()
       print(user)


You can also use the USOSClient without the context manager, but remember to close the client after you are done:

.. code-block:: python

   from usos_api.client import USOSClient

   client = USOSClient(api_base_address, consumer_key, consumer_secret)
   await client.open()
   client.load_access_token("access_token", "access_token_secret")
   user = await client.user_service.get_user()
   print(user)
   await client.close()


For more detailed usage, please refer to the full documentation.

Examples
--------

The functions are grouped in services. Most of them take ``fields``, a list of the fields you need. Without it the API
answers with a short default set, and the other fields stay ``None``.

.. code-block:: python

    # The timetable of the current user for the next seven days
    for activity in await client.timetable_service.get_user_timetable():
        print(activity.start_time, activity.name.en)

    # The timetable of two class groups: the ID of the course unit and the number of the group
    await client.timetable_service.get_groups_timetable([("1234", 1), ("5678", 2)], days=3)

    # Search functions answer with one page of results; this needs no token
    page = await client.faculty_service.search_faculties("en", query="computer science", num=20)
    print([faculty.id for faculty in page.items])
    if page.next_page:
        page = await client.faculty_service.search_faculties("en", query="computer science", num=20, start=20)

    # The latest grades and the grades of one course
    fields = ["value_symbol", "course_edition[course_name]"]
    for grade in await client.grade_service.get_latest_grades(days=30, fields=fields):
        print(grade.value, grade.course_edition.course_name.en)
    grades = await client.grade_service.get_course_edition_grades("W04-ALG", "2026/27-Z")

    # A course with its description
    course = await client.course_service.get_course("W04-ALG", fields=["name", "description", "ects_credits_simplified"])

    # The exams of the current user, with the places that are left in each group
    for exam in await client.exam_service.get_student_exams():
        for group in exam.groups or []:
            details = await client.exam_service.get_exam_group(exam.id, group.number)
            for slot in details.slots or []:
                print(slot.number, slot.capacity, slot.attendees_count)

    # The points from the tests of this term
    for test in await client.course_test_service.get_student_tests():
        root = await client.course_test_service.get_node(test.root.id, fields=["name", "subnodes_deep"])

    # The latest news with their texts; the texts are HTML written by many people, clean them before you show them
    page = await client.news_service.search_articles(num=10, fields="items[article[title|content_html]]|next_page")

    # The breaks and holidays of the next weeks
    today = date.today()
    events = await client.calendar_service.search_events("W4", start_date=today, end_date=today + timedelta(days=30))

    # What the current user has to pay
    payments = await client.payment_service.get_user_payments()

    # A photo
    photo = await client.user_service.get_photo(user.id)

    # Write an e-mail in USOSmail
    await client.mail_service.create_and_send_message("Notes", "The notes are on the page.", user_ids=[user.id])

    # Let the API tell your server about each new grade; this needs no access token
    await client.notification_service.subscribe("grades/grade", "https://app.example/usos-events", verify_token="…")

    # A room and its building
    room = await client.building_service.get_room("123", fields=["number", "building[id|name]"])

Methods without their own function
----------------------------------

:doc:`coverage` lists all methods of the API and the functions this library has for them. You can call every other
method by its name, with the parameters from the `reference <https://apps.usos.pwr.edu.pl/developers/api/>`_:

.. code-block:: python

    course = await client.call("courses/course2", course_id="W04ITE-SI0001", fields=["id", "name"])

    # Some methods answer with a file instead of JSON
    tax_form = await client.download("pit/fetch_pdf", id="1234")


Different universities
----------------------

Every university runs its own server, and the versions differ a little. The base address is all the client needs. If a
server does not have a method or a field, you get an error that names the server:

.. code-block:: python

    try:
        await client.call("attendance/get_qr_code", list_id="1")
    except MethodNotAvailableException as error:
        print(error)  # services/attendance/get_qr_code is not available on https://…

To know that before you call a method, let the client ask the server once and keep the answer:

.. code-block:: python

    installation = await client.detect_installation()
    installation.save("pwr.json")
    installation.version  # "7.3.1.1-2"
    installation.has_method("attendance/get_qr_code")  # True

    # Next time, without a request: the description takes the place of the address
    client = USOSClient(Installation.load("pwr.json"), consumer_key, consumer_secret)

Detect it again after the university has updated USOS. Only a detected description has the list of methods. One that you
write by hand, ``Installation(address, name="…", version="…")``, adds the name and the version to the errors and changes
nothing else. :doc:`installations` lists the known servers and what they lack.

Errors
------

All errors that come from the server or from the connection are kinds of ``USOSAPIException``:

.. code-block:: python

   from usos_api import ConnectionFailedException, USOSAPIException

   try:
       user = await client.user_service.get_user()
   except ConnectionFailedException:
       ...  # no answer: the server is down, the time limit is over, the certificate was not accepted
   except USOSAPIException as error:
       print(error.status, error.error, error.reason)  # for example 400 method_forbidden scope_missing

The library sends every request once and does not try again. If you repeat a request after a
``ConnectionFailedException``, do it only for functions that read: the server may have carried out a change although its
answer got lost.

A request is given up after 5 minutes. Some answers of USOS take long, but a web application will want a lower limit, in
seconds:

.. code-block:: python

   client = USOSClient(api_base_address, consumer_key, consumer_secret, timeout=30)

The address of the server has to start with ``https://``, because every request carries the access token. Addresses with
``http://`` are accepted only for ``localhost``.

Certificates
------------

The library accepts the certificate authorities of your computer and those of `certifi <https://pypi.org/project/certifi/>`_,
the list that Firefox uses. You need no settings for that, also on macOS, where the list of some builds of Python is too
old for several universities. If ``CERTIFICATE_VERIFY_FAILED`` appears anyway, update ``certifi``.

In a network with an authority of its own, add it to your computer or name its file in the variable ``SSL_CERT_FILE``.
For everything else make your own ``ssl.SSLContext``:

.. code-block:: python

   client = USOSClient(api_base_address, consumer_key, consumer_secret, ssl_context=context)

Do not switch the verification off: the access token would go to whoever answers.
