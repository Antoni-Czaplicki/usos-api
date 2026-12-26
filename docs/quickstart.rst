Getting started
===============

You need Python 3.10 or newer and an account at a university that uses USOS.

Install
-------

.. code-block:: bash

   pip install usos-api

Get a key
---------

An application identifies itself with a *consumer key* and a *consumer secret*. Every university gives out its own, and
they work only on its server.

Find the server in `the list of USOS <https://apps.usos.edu.pl/developers/api/definitions/installations/>`__ and open
``/developers/`` there, for example https://apps.usos.uj.edu.pl/developers/ at the Jagiellonian University. You get the
key as soon as you send the form.
Some universities, Wrocław Tech among them, have closed this page (*403 Forbidden*). There you have to ask the people who
run USOS.

Keep the secret out of your code. The examples read it from a ``.env`` file:

.. code-block:: ini

   USOS_CONSUMER_KEY=...
   USOS_CONSUMER_SECRET=...

The first request
-----------------

Some data is public, so the key is enough. This program looks for courses at Wrocław Tech:

.. code-block:: python

   import asyncio
   import os

   from dotenv import load_dotenv

   from usos_api import USOSClient

   load_dotenv()


   async def main():
       async with USOSClient(
           "https://apps.usos.pwr.edu.pl/",
           os.environ["USOS_CONSUMER_KEY"],
           os.environ["USOS_CONSUMER_SECRET"],
       ) as client:
           page = await client.course_service.search_courses(
               "pl", query="Analiza matematyczna", fields=["id", "name"]
           )
           for course in page.items:
               print(course.id, course.name.pl)


   asyncio.run(main())

``async with`` opens the connection and closes it at the end. In an application that runs all the time, call
``await client.open()`` when it starts and ``await client.close()`` when it stops.

From here on the examples show only what goes inside ``async with``.

Sign in
-------

For the data of a person, that person has to allow it. In a program for yourself, the simplest way is a PIN:

.. code-block:: python

   client.set_scopes(["offline_access", "studies", "grades"])
   print("Open this address:", await client.get_authorization_url())
   await client.authorize(input("PIN: "))

   user = await client.user_service.get_user()
   print(user.first_name, user.last_name)

``set_scopes`` says what you ask for. Without it you get ``offline_access`` and ``studies``, which do not include
grades.

Keep the token
--------------

After signing in, the client has an access token. Save it, and the next run needs no PIN:

.. code-block:: python

   try:
       await client.load_access_token_from_file()
   except FileNotFoundError:
       print("Open this address:", await client.get_authorization_url())
       await client.authorize(input("PIN: "))
       await client.save_access_token_to_file()

The file is ``usos_api_access_token.json`` in the current folder. Whoever has it and your key can read your data, so
add it to ``.gitignore``.

Next
----

- :doc:`signing-in`: web applications, scopes, signing out
- :doc:`reading-data`: choosing fields, search results, files
- :doc:`examples`: timetables, grades, exams, payments, e-mails
