from ..models import Term
from .base import Service


class TermService(Service):
    """
    A service for term-related operations.
    """

    async def get_term(self, term_id: str) -> Term:
        """
        Get a term by its ID.

        USOS API: `terms/term <https://apps.usos.pwr.edu.pl/developers/api/services/terms/#term>`__.

        :param term_id: The ID of the term to get.
        :return: The term.
        """
        response = await self.connection.post("services/terms/term", term_id=term_id)
        return Term.model_validate(response)

    async def get_terms(self, term_ids: list[str]) -> list[Term]:
        """
        Get terms by their IDs.

        USOS API: `terms/terms <https://apps.usos.pwr.edu.pl/developers/api/services/terms/#terms>`__.

        :param term_ids: The IDs of the terms to get.
        :return: The terms; those that do not exist are left out.
        """
        if not term_ids:
            return []

        response = await self.connection.post("services/terms/terms", term_ids=term_ids)
        return [Term.model_validate(term) for term in response.values() if term]
