import json
from dataclasses import dataclass
from pathlib import Path

from .transport import check_base_address


@dataclass(frozen=True)
class Installation:
    """
    What is known about the USOS API server of a university.

    The servers run different versions, and a few methods are missing on some of them. With this description the client
    knows that before it asks. You get one from :meth:`client.detect_installation()
    <usos_api.client.USOSClient.detect_installation>`, from a file, or you write it by hand::

        Installation("https://apps.usos.pwr.edu.pl/", version="7.3.1.1-2")

    and give it to the client in place of the address::

        USOSClient(installation, consumer_key, consumer_secret)

    :ivar base_url: The base address of the server. It has to start with ``https://``, except for ``localhost``.
    :ivar name: The name of the university.
    :ivar version: The version of USOS API, for example ``7.3.1.1-2``.
    :ivar methods: The names of all methods, for example ``services/users/user``; None if they are not known.
    """

    base_url: str
    name: str | None = None
    version: str | None = None
    methods: frozenset[str] | None = None

    def __post_init__(self) -> None:
        # The class is frozen, so the checked address cannot be assigned in the usual way.
        object.__setattr__(self, "base_url", check_base_address(self.base_url))

    def has_method(self, method: str) -> bool | None:
        """
        Tell if the server has a method.

        :param method: The name of the method, for example ``tt/student``.
        :return: True or False, or None if the methods of the server are not known.
        """
        if self.methods is None:
            return None
        return full_method_name(method) in self.methods

    def save(self, file: str | Path) -> None:
        """
        Save the description to a JSON file, so that the server has to be asked only once.

        :param file: The path of the file.
        """
        data = {
            "base_url": self.base_url,
            "name": self.name,
            "version": self.version,
            "methods": None if self.methods is None else sorted(self.methods),
        }
        Path(file).write_text(json.dumps(data, ensure_ascii=False), encoding="utf-8")

    @classmethod
    def load(cls, file: str | Path) -> "Installation":
        """
        Read a description that was saved before.

        :param file: The path of the file.
        :return: The description.
        """
        data = json.loads(Path(file).read_text(encoding="utf-8"))
        methods = data["methods"]
        return cls(
            base_url=data["base_url"],
            name=data["name"],
            version=data["version"],
            methods=None if methods is None else frozenset(methods),
        )

    def __str__(self) -> str:
        about = ", ".join(
            filter(None, (self.name, self.version and f"version {self.version}"))
        )
        return f"{self.base_url} ({about})" if about else self.base_url


def full_method_name(method: str) -> str:
    """Write the name of a method as the reference does, with ``services/`` in front."""
    return f"services/{method.strip('/').removeprefix('services/')}"
