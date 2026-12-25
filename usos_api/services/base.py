from typing import TypeAlias

from ..connection import USOSAPIConnection

#: The fields to ask for: a list, or text as in the reference. ``["id", "faculty[id|name]"]`` is the same as
#: ``"id|faculty[id|name]"``. Without it the API chooses a few fields.
Fields: TypeAlias = list[str] | str | None


class Service:
    """
    Base class of the services, which group the methods of the API by topic.
    """

    def __init__(self, connection: USOSAPIConnection) -> None:
        """
        Initialize the service.

        :param connection: The connection to use.
        """
        self.connection = connection
