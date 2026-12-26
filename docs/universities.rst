Different universities
======================

Every university has its own server with its own version of the USOS API. To switch, change the address and the key.
The current list of servers is `in the documentation of the USOS API
<https://apps.usos.edu.pl/developers/api/definitions/installations/>`__.

Let users choose their university
---------------------------------

One server can list all the others, without signing in:

.. code-block:: python

   for installation in await client.api_server_service.get_installations():
       print(installation.name, installation.base_url)

Your application needs a separate key for each server.

Methods that a server lacks
---------------------------

Older servers do not have every method and field. A call then raises an exception that names what is missing:

.. code-block:: python

   try:
       await client.call("attendance/get_qr_code", list_id="1")
   except MethodNotAvailableException as error:
       print(error)

To check before calling, ask the server once what it has:

.. code-block:: python

   installation = await client.detect_installation()
   installation.version  # "7.3.1.1-2"
   installation.has_method("attendance/get_qr_code")  # True

This takes two requests. Save the result and use it in place of the address next time:

.. code-block:: python

   installation.save("pwr.json")

   client = USOSClient(Installation.load("pwr.json"), consumer_key, consumer_secret)

Detect it again when the university updates USOS.
