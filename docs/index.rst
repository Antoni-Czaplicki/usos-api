usos-api
========

An asynchronous Python client for the `USOS API <https://apps.usos.edu.pl/developers/api/>`_, through which Polish
universities share courses, grades, timetables, exams and other data from USOS.

.. code-block:: bash

   pip install usos-api

.. code-block:: python

   import asyncio

   from usos_api import USOSClient


   async def main():
       async with USOSClient(
           "https://apps.usos.pwr.edu.pl/", "consumer key", "consumer secret"
       ) as client:
           print("Open this address:", await client.get_authorization_url())
           await client.authorize(input("PIN: "))

           user = await client.user_service.get_user()
           print(user.first_name, user.last_name)

           for activity in await client.timetable_service.get_user_timetable(days=3):
               print(activity.start_time, activity.name.pl)


   asyncio.run(main())

Start with :doc:`quickstart`, which also shows where to get the key. If you are looking for a particular function, see
:doc:`api/services/index`.

.. toctree::
   :hidden:
   :caption: Guide

   quickstart
   signing-in
   reading-data
   examples
   errors
   universities

.. toctree::
   :hidden:
   :caption: Reference

   api/client
   api/services/index
   api/models/index
   api/errors
   api/helper
   coverage
   installations
   unconfirmed-types

.. toctree::
   :hidden:
   :caption: Project

   design
   Changelog <https://github.com/Antoni-Czaplicki/usos-api/blob/master/CHANGELOG.md>
   GitHub <https://github.com/Antoni-Czaplicki/usos-api>
   PyPI <https://pypi.org/project/usos-api/>
