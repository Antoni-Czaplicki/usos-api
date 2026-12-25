from ..models import PlacementTest, PlacementTestResult
from .base import Fields, Service


class PlacementTestService(Service):
    """
    Placement tests, for example in foreign languages.
    """

    async def get_test_ids(
        self,
    ) -> list[str]:
        """
        Get the IDs of all placement tests.

        USOS API: `plctests/tests_index <https://apps.usos.pwr.edu.pl/developers/api/services/plctests/#tests_index>`__.

        :return: The IDs.
        """
        response: list[str] = await self.connection.post(
            "services/plctests/tests_index"
        )
        return response

    async def get_test(
        self,
        test_id: str,
        fields: Fields = None,
    ) -> PlacementTest:
        """
        Get a placement test.

        USOS API: `plctests/test <https://apps.usos.pwr.edu.pl/developers/api/services/plctests/#test>`__.

        :param test_id: ID of the test.
        :param fields: The fields you want to get.
        :return: The placement test.
        """
        response = await self.connection.post(
            "services/plctests/test", id=test_id, fields=fields
        )
        return PlacementTest.model_validate(response)

    async def get_result(
        self,
        test_id: str,
        fields: Fields = None,
    ) -> PlacementTestResult:
        """
        Get the result of the current user from a placement test.

        USOS API: `plctests/test_result <https://apps.usos.pwr.edu.pl/developers/api/services/plctests/#test_result>`__, scopes: ``placement_tests``.

        :param test_id: ID of the test.
        :param fields: The fields you want to get.
        :return: The placement test result.
        """
        response = await self.connection.post(
            "services/plctests/test_result", test_id=test_id, fields=fields
        )
        return PlacementTestResult.model_validate(response)

    async def get_results(
        self,
        fields: Fields = None,
    ) -> dict[str, PlacementTestResult]:
        """
        Get all results of the current user.

        USOS API: `plctests/user <https://apps.usos.pwr.edu.pl/developers/api/services/plctests/#user>`__, scopes: ``placement_tests``.

        :param fields: The fields you want to get.
        :return: The results by the ID of the test.
        """
        response = await self.connection.post("services/plctests/user", fields=fields)
        return {
            key: PlacementTestResult.model_validate(value)
            for key, value in response.items()
            if value is not None
        }
