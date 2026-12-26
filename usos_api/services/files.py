from ..models import SharedFile
from .base import Service


class FileService(Service):
    """
    Files that are kept in USOS API, for example the documents of the user.
    """

    async def get_file(
        self,
        file_id: str,
    ) -> bytes:
        """
        Get the content of a file, for example of a document (``Document.id_blobbox``).

        USOS API: `blobbox/get <https://apps.usos.pwr.edu.pl/developers/api/services/blobbox/#get>`__.

        :param file_id: ID of the file.
        :return: The content of the file.
        """
        return await self.connection.download("services/blobbox/get", blob_id=file_id)

    async def get_content_type(
        self,
        file_id: str,
    ) -> str | None:
        """
        Get the type of the content of a file, for example ``application/pdf``. The API guesses it from the content.

        USOS API: `blobbox/inspect_blob <https://apps.usos.pwr.edu.pl/developers/api/services/blobbox/#inspect_blob>`__.

        :param file_id: ID of the file.
        :return: The type of the content.
        """
        response = await self.connection.post(
            "services/blobbox/inspect_blob", blob_id=file_id
        )
        content_type: str | None = response["content_type"]
        return content_type

    async def parse_link(
        self,
        link: str,
    ) -> SharedFile:
        """
        Get what a link to a file stands for.

        USOS API: `fileshare/parse_link <https://apps.usos.pwr.edu.pl/developers/api/services/fileshare/#parse_link>`__.

        :param link: The link to a file.
        :return: The file and its owner.
        """
        response = await self.connection.post(
            "services/fileshare/parse_link", link=link
        )
        return SharedFile.model_validate(response)
