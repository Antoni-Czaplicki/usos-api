Errors and time limits
======================

Everything that goes wrong on the server or on the way to it raises a ``USOSAPIException``:

.. code-block:: python

   from usos_api import ConnectionFailedException, USOSAPIException

   try:
       grades = await client.grade_service.get_latest_grades()
   except ConnectionFailedException:
       print("USOS does not answer")
   except USOSAPIException as error:
       print(error.status, error.error, error.reason)

If the token has no ``grades`` scope, this prints ``400 method_forbidden scope_missing``.

.. list-table::
   :header-rows: 1
   :widths: 40 60

   * - Exception
     - When
   * - ``USOSAPIException``
     - The server refused the request. ``error.details`` has everything it said.
   * - ``ConnectionFailedException``
     - There was no complete answer: the server is down, the time limit has passed, or the certificate was rejected.
   * - ``MethodNotAvailableException``
     - This server does not have the method. See :doc:`universities`.
   * - ``FieldNotAvailableException``
     - This server does not have one of the fields. ``error.field`` is its name.

The last three are kinds of ``USOSAPIException``.

Time limit
----------

A request can take up to five minutes, because some answers of USOS really are that slow. In a web application set a
lower limit, in seconds:

.. code-block:: python

   client = USOSClient(api_base_address, consumer_key, consumer_secret, timeout=30)

Trying again
------------

The library never repeats a request. After a ``ConnectionFailedException`` you can safely repeat functions that read.
Be careful with those that change something: the server may have done it, and only the answer got lost.

Certificates
------------

The library trusts the certificate authorities of your computer and those of
`certifi <https://pypi.org/project/certifi/>`_. If you see ``CERTIFICATE_VERIFY_FAILED``, update ``certifi`` first.

In a company network with its own authority, put the path of its file in the variable ``SSL_CERT_FILE``, or pass your own
``ssl.SSLContext``:

.. code-block:: python

   client = USOSClient(
       api_base_address, consumer_key, consumer_secret, ssl_context=context
   )

Do not turn the check off. Every request carries the access token, and it would go to whoever answers. For the same
reason the address has to start with ``https://``; only ``localhost`` may use ``http://``.

Logs
----

The library uses the ``logging`` module and writes from the level ``INFO``. The names of the loggers are ``USOSClient``,
``AuthManager``, ``usos-api`` and ``usos-api-download``.
