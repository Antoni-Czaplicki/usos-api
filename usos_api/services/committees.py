from ..models import Committee, CommitteeFunction
from .base import Fields, Service


class CommitteeService(Service):
    """
    Committees of the university.
    """

    async def get_committees(
        self,
        faculty_id: str | None = None,
        with_subfaculties: bool | None = None,
        fields: Fields = None,
    ) -> list[Committee]:
        """
        Get all committees, or those of a faculty.

        USOS API: `committees/committees_index <https://apps.usos.pwr.edu.pl/developers/api/services/committees/#committees_index>`__.

        :param faculty_id: Only committees of this faculty.
        :param with_subfaculties: Also committees of the units below this faculty.
        :param fields: The fields you want to get.
        :return: The committees.
        """
        response = await self.connection.post(
            "services/committees/committees_index",
            faculty_id=faculty_id,
            with_subfaculties=with_subfaculties,
            fields=fields,
        )
        return [Committee.model_validate(item) for item in response]

    async def get_committee(
        self,
        committee_id: str,
        fields: Fields = None,
    ) -> Committee:
        """
        Get a committee.

        USOS API: `committees/committee <https://apps.usos.pwr.edu.pl/developers/api/services/committees/#committee>`__.

        :param committee_id: ID of the committee.
        :param fields: The fields you want to get.
        :return: The committee.
        """
        response = await self.connection.post(
            "services/committees/committee", id=committee_id, fields=fields
        )
        return Committee.model_validate(response)

    async def get_function(
        self,
        function_id: str,
        fields: Fields = None,
    ) -> CommitteeFunction:
        """
        Get a function in committees.

        USOS API: `committees/function <https://apps.usos.pwr.edu.pl/developers/api/services/committees/#function>`__.

        :param function_id: ID of the function.
        :param fields: The fields you want to get.
        :return: The committee function.
        """
        response = await self.connection.post(
            "services/committees/function", id=function_id, fields=fields
        )
        return CommitteeFunction.model_validate(response)
