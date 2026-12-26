Full API documentation
===========================


.. toctree::

Client
^^^^^^

.. autoclass:: usos_api.client.USOSClient
   :members:
   :show-inheritance:

Connection
^^^^^^^^^^

.. autoclass:: usos_api.connection.USOSAPIConnection
   :members:
   :show-inheritance:

Installation
^^^^^^^^^^^^

.. autoclass:: usos_api.installation.Installation
   :members:

Errors
^^^^^^

.. automodule:: usos_api.exceptions
   :members: USOSAPIException, MethodNotAvailableException, FieldNotAvailableException
   :show-inheritance:

Auth
^^^^

.. autoclass:: usos_api.auth.AuthManager
   :members:
   :show-inheritance:

logger
^^^^^^

.. automodule:: usos_api.logger
   :members:


Services
^^^^^^^^

.. automodule:: usos_api.services
   :members:


Models
^^^^^^

.. automodule:: usos_api.models
   :members:
   :exclude-members: described_by, model_config


Helper
^^^^^^

.. autoclass:: usos_api.helper.APIHelper
   :members:
   :show-inheritance: