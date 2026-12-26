from ..connection import USOSAPIConnection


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
