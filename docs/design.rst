How the library is built
========================

The USOS API has almost 600 methods. It describes itself in a reference, but gives most types only in words ("a LangDict
object with the name", "ID of the course"), so generated code would be guesswork. The library has three parts instead:

1. ``client.call("module/method", ...)`` reaches every method and returns the answer as it came.
2. ``usos_api/services`` and ``usos_api/models`` have functions and models written by hand.
3. ``reference/`` has a saved copy of the reference, and ``scripts/reference.py`` compares the code with it. It runs with
   the tests and finds wrong names, missing arguments and wrong types without a server.

Adding a method
---------------

1. Read its reference: ``uv run scripts/reference.py show tt/student``.
2. Write the function next to the others from its module, and a model if it returns a new object.
3. ``tests/test_every_method.py`` calls the function with an answer made from its types. Add your own test if the function
   changes the answer.
4. Run ``uv run scripts/reference.py check`` and ``uv run scripts/reference.py docs``.

A new service also needs a line in ``docs/_ext/api_pages.py``.

Rules
-----

Functions
   - ``fields`` is a list or text (``["id", "name"]`` or ``"id|name"``) and goes to the server unchanged.
   - The docstring links to the method in the reference and names its scopes. The check compares both.
   - Only ``usos_api/encoding.py`` turns parameters into text.

Models
   - Every field can be ``None``. Lists that were never ``None`` in older versions are empty instead.
   - IDs are text in new models.
   - Two-language texts are ``LangDict``. Dates are ``date`` and ``datetime`` without a time zone.
   - Unknown fields in an answer are ignored, because the API adds fields without notice.

Types
   - ``Unconfirmed[int]`` marks a field whose type the reference does not state. A value of another type is kept.
   - ``IN_OTHER_WORDS`` in the script holds the unusual wordings of the reference.
   - ``DIFFERENT`` holds the fields that differ on purpose, with the reason.

Requests
   - They go through ``usos_api/transport.py``, which checks the address and the certificate and sets the time limit.
   - Nothing is sent twice.

Tests
   - ``tests/test_answers.py`` builds an answer for every object from the reference, also with ``null`` in each field and
     without each field.
   - ``tests/answers`` has real public answers. They can be about courses, rooms and grades, never about people.

Methods without a function
--------------------------

:doc:`coverage` lists them, and ``client.call()`` reaches them. They were left out on purpose:

- methods that need an administrative key, and deprecated methods
- older or smaller versions of methods that have a function: ``courses/course2``, ``users/user2``,
  ``events2/generate_one_time_code`` and, in ``crstests``, ``participant``, ``lecturer``, ``root_node``, ``root_nodes``,
  ``folder_node``, ``task_node``, ``grade_node``, ``user_point`` and ``user_grade``
- ``events2/update_event_channel``, ``update_event_schedule``, ``update_event_type``, ``update_statement`` and
  ``update_user_preference``: the reference does not say what to send
- ``oauth/proxy``, and ``oauth/revoke_consumer_key``, which ends the access of the whole application
- ``blobbox/put_unsigned``: the answer does not say how to reach the file

Refreshing the reference
------------------------

.. code-block:: bash

   uv run scripts/update_reference.py
   git diff reference/
   uv run scripts/reference.py check

The first command reads the documentation on the `mother server <https://apps.usos.edu.pl/developers/api/>`_, where the
authors of the USOS API publish it. It needs no key and takes less than a minute. The authors ask not to call API methods
on that server, so the script reads the pages. Five methods that the library uses are not described there and come from
the server of Wrocław Tech. The diff shows what changed in the API, and the check shows what that means for the code.
