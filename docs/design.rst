How this library is built
=========================

The USOS API has almost 600 methods and describes itself, but it gives most types only as text ("a LangDict object
with the name", "ID of the course"). Code generated from that would be guessed and hard to read. Code written by hand
for everything would be too much to look after. So the library has three parts:

1. **A general call.** ``client.call("module/method", …)`` reaches every method, also those added later, and returns
   the answer as it came.
2. **Functions and models written by hand** for what applications use, in ``usos_api/services`` and
   ``usos_api/models``.
3. **A saved copy of the reference** in ``reference/`` and a script that compares the code with it. The tests workflow
   runs the script, so a wrong name, a missing argument or a wrong type is found without a server.

Rules
-----

- *Field selectors*: a function takes ``fields`` as a list or as text (``["id", "name"]`` or ``"id|name"``) and passes
  it on. Without it the function or the API chooses the fields. Fields you did not ask for are ``None``.
- *Scopes*: the docstring names the scopes a function needs; the application asks for them with ``set_scopes``.
- *Texts in two languages* are ``LangDict`` objects, *dates* are ``date`` and ``datetime`` objects without a time
  zone, because the API sends local time.
- *Parameters* are written by ``usos_api/encoding.py`` only.
- *IDs* are text in new models, as the reference asks for.
- *Types* of the fields are compared with the reference. ``Unconfirmed[int]`` marks a field for which it gives no exact
  type; a value of another type is kept as it came. If the reference gives the type in unusual words, those words stand
  in ``IN_OTHER_WORDS`` in the script. A field that differs on purpose stands in ``DIFFERENT``, with the reason.
- *Answers in tests* come from outside the models too: ``tests/test_answers.py`` builds one for every object from the
  saved reference, with ``null`` in place of each field and without each field, and reads real public answers from
  ``tests/answers``. These may be about courses, rooms and grades, never about people.
- *Null*: every field can be ``None``, lists that were never ``None`` in older versions are empty instead.
- *The address* of the server is only in the ``Installation`` of the connection.
- *Requests* go through ``usos_api/transport.py``, which checks the address and the certificate, limits the
  time and turns every problem with the connection into a ``ConnectionFailedException``. Nothing is sent twice.
- *Unknown fields* in an answer are ignored. The API adds fields without notice.

Methods without a function
--------------------------

:doc:`coverage` lists them, and ``client.call()`` reaches them. They were left out on purpose:

- methods that need an administrative key, and deprecated methods;
- older or smaller versions of methods that have a function: ``courses/course2``, ``users/user2`` and, in ``crstests``,
  ``participant``, ``lecturer``, ``root_node``, ``root_nodes``, ``folder_node``, ``task_node``, ``grade_node``,
  ``user_point`` and ``user_grade``, and ``events2/generate_one_time_code``;
- ``events2/update_event_channel``, ``update_event_schedule``, ``update_event_type``, ``update_statement`` and
  ``update_user_preference``: the reference does not say what to send;
- ``oauth/proxy``, and ``oauth/revoke_consumer_key``, which ends the access of the whole application;
- ``blobbox/put_unsigned``: the answer does not say how to reach the file.

Adding a method
---------------

1. Read its reference: ``uv run scripts/reference.py show tt/student``.
2. Write the function next to the others of its module, and a model if it returns a new object.
3. ``tests/test_every_method.py`` calls it with an answer made from its types. Add a test of your own if the function
   changes the answer.
4. Run ``uv run scripts/reference.py check`` and ``uv run scripts/reference.py docs``.

Refreshing the reference
------------------------

``uv run scripts/update_reference.py --cache /tmp/usos-reference`` downloads the reference and the list of
installations again; it needs no key and takes a few minutes. ``git diff reference/`` then shows what has changed, and
``uv run scripts/reference.py check`` shows what that means for the code.
