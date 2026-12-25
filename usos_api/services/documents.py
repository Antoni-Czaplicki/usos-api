from typing import Any

from ..models import Document
from .base import Fields, Service


class DocumentService(Service):
    """
    Official documents sent to the current user, for example decisions.
    """

    async def get_documents(
        self,
        fields: Fields = None,
    ) -> list[Document]:
        """
        Get the documents of the current user.

        USOS API: `adm_documents/user_documents <https://apps.usos.pwr.edu.pl/developers/api/services/adm_documents/#user_documents>`__, scopes: ``adm_documents``.

        :param fields: The fields you want to get.
        :return: The documents.
        """
        response = await self.connection.post(
            "services/adm_documents/user_documents", fields=fields
        )
        return [Document.model_validate(item) for item in response]

    async def get_document(
        self,
        document_id: str,
        fields: Fields = None,
    ) -> Document:
        """
        Get a document.

        USOS API: `adm_documents/document <https://apps.usos.pwr.edu.pl/developers/api/services/adm_documents/#document>`__, scopes: ``adm_documents``.

        :param document_id: ID of the document.
        :param fields: The fields you want to get.
        :return: The document.
        """
        response = await self.connection.post(
            "services/adm_documents/document", id=document_id, fields=fields
        )
        return Document.model_validate(response)

    async def send_code(
        self,
        document_id: str,
        lang: str | None = None,
    ) -> dict[str, Any]:
        """
        Send the code that is needed to receive a document to the user by e-mail.

        USOS API: `adm_documents/generate_code <https://apps.usos.pwr.edu.pl/developers/api/services/adm_documents/#generate_code>`__, scopes: ``adm_documents``.

        :param document_id: ID of the document.
        :param lang: The language of the e-mail, ``pl`` or ``en``; Polish if left out.
        :return: ``email``, the address, and ``date``, the time.
        """
        response: dict[str, Any] = await self.connection.post(
            "services/adm_documents/generate_code", id=document_id, lang=lang
        )
        return response

    async def receive_document(
        self,
        document_id: str,
        code: str,
    ) -> dict[str, Any]:
        """
        Receive a document with the code from the e-mail. This has legal effects, as a signature on a receipt.

        USOS API: `adm_documents/receive <https://apps.usos.pwr.edu.pl/developers/api/services/adm_documents/#receive>`__, scopes: ``adm_documents``.

        :param document_id: ID of the document.
        :param code: The code from the e-mail.
        :return: An empty dictionary, or ``status`` and ``message`` if the code is wrong.
        """
        response: dict[str, Any] = await self.connection.post(
            "services/adm_documents/receive", id=document_id, code=code
        )
        return response

    async def get_receipt(
        self,
        document_id: str,
    ) -> bytes:
        """
        Get the official confirmation that a document was received (UPO) as an XML file.

        USOS API: `adm_documents/get_upo <https://apps.usos.pwr.edu.pl/developers/api/services/adm_documents/#get_upo>`__, scopes: ``adm_documents``.

        :param document_id: ID of the document.
        :return: The content of the file.
        """
        return await self.connection.download(
            "services/adm_documents/get_upo", adm_document_id=document_id
        )

    async def get_delivery_confirmation(
        self,
        document_id: str,
    ) -> bytes:
        """
        Get the official confirmation that a document was delivered (UPD) as an XML file.

        USOS API: `adm_documents/get_upd <https://apps.usos.pwr.edu.pl/developers/api/services/adm_documents/#get_upd>`__, scopes: ``adm_documents``.

        :param document_id: ID of the document.
        :return: The content of the file.
        """
        return await self.connection.download(
            "services/adm_documents/get_upd", adm_document_id=document_id
        )
