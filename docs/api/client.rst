Client
======

.. autoclass:: usos_api.client.USOSClient
   :members:
   :member-order: bysource

Installation
------------

.. autoclass:: usos_api.installation.Installation
   :members:

Connection
----------

The client keeps this object in ``client.connection``. You need it only to sign out or to send a request the client has
no function for.

.. autoclass:: usos_api.connection.USOSAPIConnection
   :members: post, get, download, upload, test_connection
   :member-order: bysource

Tokens
------

``client.connection.auth_manager`` holds the tokens of the client.

.. autoclass:: usos_api.auth.AuthManager
   :members: get_access_token, get_request_token, logout
   :member-order: bysource
