Signing in
==========

USOS API uses OAuth 1.0a. The user signs in on the page of the university and your application gets a token. It never
sees the password.

Scopes
------

A scope is a permission. The user sees the list before agreeing, so ask only for what you use.

.. code-block:: python

   client.set_scopes(["offline_access", "studies", "grades"])

Set the scopes before ``get_authorization_url()``. To add one later, the user has to sign in again.

.. list-table::
   :header-rows: 1
   :widths: 30 70

   * - Scope
     - What it allows
   * - *none*
     - ID, name and other basic data, always included
   * - ``offline_access``
     - A token that keeps working. Without it the token stops after two hours, or earlier if the user signs out of USOS.
   * - ``studies``
     - Courses, groups, timetable, registrations
   * - ``grades``
     - Grades
   * - ``crstests``
     - Points and grades from course tests
   * - ``email``
     - The e-mail address
   * - ``payments``
     - Payments
   * - ``mailclient``
     - Writing and sending messages in USOSmail

There are 28 of them. ``await client.api_documentation_service.get_scopes()`` lists all with descriptions, and
:doc:`api/services/index` shows which functions need which.

In a web application
--------------------

Give the address the user should come back to. USOS adds the PIN to it, so nobody has to type anything.

Before you send the user to USOS, save the request token, for example in the session. The user may come back to another
process of your application:

.. code-block:: python

   url = await client.get_authorization_url("https://app.example/usos/callback")
   auth_manager = client.connection.auth_manager
   request_token, request_token_secret = auth_manager.get_request_token()

The user comes back with ``oauth_token`` and ``oauth_verifier`` in the address. ``oauth_token`` is the request token.
Use it to find the saved secret:

.. code-block:: python

   access_token, access_token_secret = await client.authorize(
       oauth_verifier, request_token, request_token_secret
   )

A request token is valid for about half an hour.

.. important::

   Use a separate ``USOSClient`` for each user. A client holds one access token, so sharing it would show one user the
   data of another.

Saving tokens
-------------

``authorize()`` returns the token and its secret. Save both, encrypted if you can, and load them into a new client:

.. code-block:: python

   client.load_access_token(access_token, access_token_secret)

For scripts there are ``save_access_token_to_file()`` and ``load_access_token_from_file()``. The file can be read only
by your account on the computer.

A user can withdraw access at any time in the settings of USOSapps. The next request then ends with a
``USOSAPIException`` with the status 401, and the user has to sign in again.

Signing out
-----------

This makes the token invalid on the server:

.. code-block:: python

   await client.connection.auth_manager.logout()
