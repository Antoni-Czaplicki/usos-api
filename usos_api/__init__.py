from importlib.metadata import PackageNotFoundError, version

from .client import USOSClient
from .exceptions import (
    ConnectionFailedException,
    FieldNotAvailableException,
    MethodNotAvailableException,
    USOSAPIException,
)
from .installation import Installation
from .logger import get_logger

try:
    __version__ = version("usos-api")
except PackageNotFoundError:  # the source was copied and not installed
    __version__ = "0+unknown"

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
