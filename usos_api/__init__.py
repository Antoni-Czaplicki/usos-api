from importlib.metadata import version

from .client import USOSClient
from .exceptions import (
    ConnectionFailedException,
    FieldNotAvailableException,
    MethodNotAvailableException,
    USOSAPIException,
)
from .installation import Installation
from .logger import get_logger

__version__ = version("usos-api")

__all__ = [
    "ConnectionFailedException",
    "FieldNotAvailableException",
    "Installation",
    "MethodNotAvailableException",
    "USOSAPIException",
    "USOSClient",
    "__version__",
    "get_logger",
]
