from datetime import date

from ..models import Term
from .base import Service


class TermService(Service):
    """
    Academic years, semesters and trimesters.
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

    async def get_terms_index(
        self,
        term_type: str | None = None,
        active_only: bool | None = None,
    ) -> list[Term]:
        """
        Get all terms, the oldest first.

        USOS API: `terms/terms_index <https://apps.usos.pwr.edu.pl/developers/api/services/terms/#terms_index>`__.

        :param term_type: One of: ``year``, ``semester``, ``trimester``; all if left out.
        :param active_only: Only active terms.
        :return: The terms.
        """
        response = await self.connection.post(
            "services/terms/terms_index", term_type=term_type, active_only=active_only
        )
        return [Term.model_validate(item) for item in response]

    async def search_terms(
        self,
        query: str | None = None,
        min_finish_date: date | None = None,
        max_start_date: date | None = None,
    ) -> list[Term]:
        """
        Search the terms by name, ID and dates.

        USOS API: `terms/search <https://apps.usos.pwr.edu.pl/developers/api/services/terms/#search>`__.

        :param query: A part of the name or ID of the term.
        :param min_finish_date: Only terms that finish on this day or later.
        :param max_start_date: Only terms that start on this day or earlier.
        :return: The terms.
        """
        response = await self.connection.post(
            "services/terms/search",
            query=query,
            min_finish_date=min_finish_date,
            max_start_date=max_start_date,
        )
        return [Term.model_validate(item) for item in response]
