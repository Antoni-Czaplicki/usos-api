from ..models import Building, PhoneNumber, PhoneType, Room
from .base import Fields, Service


class BuildingService(Service):
    """
    Buildings, rooms and phone numbers of the university.
    """

    async def get_buildings_index(
        self,
        fac_ids: list[str] | None = None,
        fields: Fields = None,
    ) -> list[Building]:
        """
        Get all buildings.

        USOS API: `geo/building_index <https://apps.usos.pwr.edu.pl/developers/api/services/geo/#building_index>`__.

        :param fac_ids: Pipe-separated list of faculty IDs.
        :param fields: The fields you want to get.
        :return: The buildings.
        """
        response = await self.connection.post(
            "services/geo/building_index", fac_ids=fac_ids, fields=fields
        )
        return [Building.model_validate(item) for item in response]

    async def get_building(
        self,
        building_id: str,
        fields: Fields = None,
    ) -> Building:
        """
        Get a building.

        USOS API: `geo/building2 <https://apps.usos.pwr.edu.pl/developers/api/services/geo/#building2>`__.

        :param building_id: ID of the building.
        :param fields: The fields you want to get.
        :return: The building.
        """
        response = await self.connection.post(
            "services/geo/building2", building_id=building_id, fields=fields
        )
        return Building.model_validate(response)

    async def get_buildings(
        self,
        building_ids: list[str],
        fields: Fields = None,
    ) -> dict[str, Building]:
        """
        Get several buildings.

        USOS API: `geo/buildings2 <https://apps.usos.pwr.edu.pl/developers/api/services/geo/#buildings2>`__.

        :param building_ids: Pipe-separated list of building IDs.
        :param fields: The fields you want to get.
        :return: The buildings by ID; those that do not exist are left out.
        """
        response = await self.connection.post(
            "services/geo/buildings2", building_ids=building_ids, fields=fields
        )
        return {
            key: Building.model_validate(value)
            for key, value in response.items()
            if value is not None
        }

    async def get_room(
        self,
        room_id: str,
        fields: Fields = None,
    ) -> Room:
        """
        Get a room.

        USOS API: `geo/room <https://apps.usos.pwr.edu.pl/developers/api/services/geo/#room>`__.

        :param room_id: ID of the room.
        :param fields: The fields you want to get.
        :return: The room.
        """
        response = await self.connection.post(
            "services/geo/room", room_id=room_id, fields=fields
        )
        return Room.model_validate(response)

    async def get_rooms(
        self,
        room_ids: list[str],
        fields: Fields = None,
    ) -> dict[str, Room]:
        """
        Get several rooms.

        USOS API: `geo/rooms <https://apps.usos.pwr.edu.pl/developers/api/services/geo/#rooms>`__.

        :param room_ids: Pipe-separated list of room IDs.
        :param fields: The fields you want to get.
        :return: The rooms by ID; those that do not exist are left out.
        """
        response = await self.connection.post(
            "services/geo/rooms", room_ids=room_ids, fields=fields
        )
        return {
            key: Room.model_validate(value)
            for key, value in response.items()
            if value is not None
        }

    async def get_phone_number(
        self,
        phone_id: str,
        fields: Fields = None,
    ) -> PhoneNumber:
        """
        Get a phone number.

        USOS API: `phones/phone_number <https://apps.usos.pwr.edu.pl/developers/api/services/phones/#phone_number>`__.

        :param phone_id: Identifier of a phone in database.
        :param fields: The fields you want to get.
        :return: The phone number.
        """
        response = await self.connection.post(
            "services/phones/phone_number", phone_id=phone_id, fields=fields
        )
        return PhoneNumber.model_validate(response)

    async def get_phone_type(
        self,
        id: str,
        fields: Fields = None,
    ) -> PhoneType:
        """
        Get a type of phone.

        USOS API: `phones/phone_type <https://apps.usos.pwr.edu.pl/developers/api/services/phones/#phone_type>`__.

        :param id: Id of a type.
        :param fields: The fields you want to get.
        :return: The phone type.
        """
        response = await self.connection.post(
            "services/phones/phone_type", id=id, fields=fields
        )
        return PhoneType.model_validate(response)
