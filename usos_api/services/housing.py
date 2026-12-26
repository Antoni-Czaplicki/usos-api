from datetime import datetime

from ..models import (
    AllocationPeriod,
    Dormitory,
    DormitoryAssignment,
    DormitoryResidence,
    DormitoryRoom,
    DormitoryRoomType,
    ResidentType,
    User,
)
from .base import Fields, Service


class HousingService(Service):
    """
    Dormitories. Everything about rooms and residents needs a user who administers a dormitory.
    """

    async def get_dormitories_index(
        self,
        fields: Fields = None,
    ) -> list[Dormitory]:
        """
        Get all dormitories.

        USOS API: `housing/dormitory_index <https://apps.usos.pwr.edu.pl/developers/api/services/housing/#dormitory_index>`__.

        :param fields: The fields you want to get.
        :return: The dormitories.
        """
        response = await self.connection.post(
            "services/housing/dormitory_index", fields=fields
        )
        return [Dormitory.model_validate(item) for item in response]

    async def get_dormitory(
        self,
        dormitory_id: str,
        fields: Fields = None,
    ) -> Dormitory:
        """
        Get a dormitory.

        USOS API: `housing/dormitory <https://apps.usos.pwr.edu.pl/developers/api/services/housing/#dormitory>`__.

        :param dormitory_id: ID of the dormitory.
        :param fields: The fields you want to get.
        :return: The dormitory.
        """
        response = await self.connection.post(
            "services/housing/dormitory", dormitory_id=dormitory_id, fields=fields
        )
        return Dormitory.model_validate(response)

    async def get_dormitories(
        self,
        dormitory_ids: list[str],
        fields: Fields = None,
    ) -> dict[str, Dormitory]:
        """
        Get several dormitories.

        USOS API: `housing/dormitories <https://apps.usos.pwr.edu.pl/developers/api/services/housing/#dormitories>`__.

        :param dormitory_ids: IDs of the dormitories.
        :param fields: The fields you want to get.
        :return: The dormitories by ID; those that do not exist are left out.
        """
        response = await self.connection.post(
            "services/housing/dormitories", dormitory_ids=dormitory_ids, fields=fields
        )
        return {
            key: Dormitory.model_validate(value)
            for key, value in response.items()
            if value is not None
        }

    async def get_room(
        self,
        room_id: str,
        fields: Fields = None,
    ) -> DormitoryRoom:
        """
        Get a room of a dormitory.

        USOS API: `housing/dormroom <https://apps.usos.pwr.edu.pl/developers/api/services/housing/#dormroom>`__, scopes: ``dorm_admin``.

        :param room_id: ID of the room.
        :param fields: The fields you want to get.
        :return: The room.
        """
        response = await self.connection.post(
            "services/housing/dormroom", dormroom_id=room_id, fields=fields
        )
        return DormitoryRoom.model_validate(response)

    async def get_rooms(
        self,
        room_ids: list[str],
        fields: Fields = None,
    ) -> dict[str, DormitoryRoom]:
        """
        Get several rooms of dormitories.

        USOS API: `housing/dormrooms <https://apps.usos.pwr.edu.pl/developers/api/services/housing/#dormrooms>`__, scopes: ``dorm_admin``.

        :param room_ids: IDs of the rooms.
        :param fields: The fields you want to get.
        :return: The rooms by ID; those that do not exist are left out.
        """
        response = await self.connection.post(
            "services/housing/dormrooms", dormroom_ids=room_ids, fields=fields
        )
        return {
            key: DormitoryRoom.model_validate(value)
            for key, value in response.items()
            if value is not None
        }

    async def get_room_types_index(
        self,
        fields: Fields = None,
    ) -> list[DormitoryRoomType]:
        """
        Get all types of rooms.

        USOS API: `housing/dormroom_type_index <https://apps.usos.pwr.edu.pl/developers/api/services/housing/#dormroom_type_index>`__.

        :param fields: The fields you want to get.
        :return: The types of rooms.
        """
        response = await self.connection.post(
            "services/housing/dormroom_type_index", fields=fields
        )
        return [DormitoryRoomType.model_validate(item) for item in response]

    async def get_room_type(
        self,
        room_type_id: str,
        fields: Fields = None,
    ) -> DormitoryRoomType:
        """
        Get a type of rooms.

        USOS API: `housing/dormroom_type <https://apps.usos.pwr.edu.pl/developers/api/services/housing/#dormroom_type>`__.

        :param room_type_id: ID of the room type.
        :param fields: The fields you want to get.
        :return: The type of rooms.
        """
        response = await self.connection.post(
            "services/housing/dormroom_type",
            dormroom_type_id=room_type_id,
            fields=fields,
        )
        return DormitoryRoomType.model_validate(response)

    async def get_room_types(
        self,
        room_type_ids: list[str],
        fields: Fields = None,
    ) -> dict[str, DormitoryRoomType]:
        """
        Get several types of rooms.

        USOS API: `housing/dormroom_types <https://apps.usos.pwr.edu.pl/developers/api/services/housing/#dormroom_types>`__.

        :param room_type_ids: IDs of the room types.
        :param fields: The fields you want to get.
        :return: The types of rooms by ID; those that do not exist are left out.
        """
        response = await self.connection.post(
            "services/housing/dormroom_types",
            dormroom_type_ids=room_type_ids,
            fields=fields,
        )
        return {
            key: DormitoryRoomType.model_validate(value)
            for key, value in response.items()
            if value is not None
        }

    async def get_resident_types_index(
        self,
        fields: Fields = None,
    ) -> list[ResidentType]:
        """
        Get all types of residents.

        USOS API: `housing/resident_type_index <https://apps.usos.pwr.edu.pl/developers/api/services/housing/#resident_type_index>`__.

        :param fields: The fields you want to get.
        :return: The types of residents.
        """
        response = await self.connection.post(
            "services/housing/resident_type_index", fields=fields
        )
        return [ResidentType.model_validate(item) for item in response]

    async def get_resident_type(
        self,
        resident_type_id: str,
        fields: Fields = None,
    ) -> ResidentType:
        """
        Get a type of residents.

        USOS API: `housing/resident_type <https://apps.usos.pwr.edu.pl/developers/api/services/housing/#resident_type>`__.

        :param resident_type_id: ID of the resident type.
        :param fields: The fields you want to get.
        :return: The type of residents.
        """
        response = await self.connection.post(
            "services/housing/resident_type",
            resident_type_id=resident_type_id,
            fields=fields,
        )
        return ResidentType.model_validate(response)

    async def get_resident_types(
        self,
        resident_type_ids: list[str],
        fields: Fields = None,
    ) -> dict[str, ResidentType]:
        """
        Get several types of residents.

        USOS API: `housing/resident_types <https://apps.usos.pwr.edu.pl/developers/api/services/housing/#resident_types>`__.

        :param resident_type_ids: IDs of the resident types.
        :param fields: The fields you want to get.
        :return: The types of residents by ID; those that do not exist are left out.
        """
        response = await self.connection.post(
            "services/housing/resident_types",
            resident_type_ids=resident_type_ids,
            fields=fields,
        )
        return {
            key: ResidentType.model_validate(value)
            for key, value in response.items()
            if value is not None
        }

    async def get_allocation_periods_index(
        self,
        fields: Fields = None,
    ) -> list[AllocationPeriod]:
        """
        Get all periods for which places in dormitories are given, the oldest first.

        USOS API: `housing/allocation_period_index <https://apps.usos.pwr.edu.pl/developers/api/services/housing/#allocation_period_index>`__.

        :param fields: The fields you want to get.
        :return: The periods.
        """
        response = await self.connection.post(
            "services/housing/allocation_period_index", fields=fields
        )
        return [AllocationPeriod.model_validate(item) for item in response]

    async def get_allocation_period(
        self,
        allocation_period_id: str,
        fields: Fields = None,
    ) -> AllocationPeriod:
        """
        Get a period for which places in dormitories are given.

        USOS API: `housing/allocation_period <https://apps.usos.pwr.edu.pl/developers/api/services/housing/#allocation_period>`__.

        :param allocation_period_id: ID of the allocation period.
        :param fields: The fields you want to get.
        :return: The period.
        """
        response = await self.connection.post(
            "services/housing/allocation_period",
            allocation_period_id=allocation_period_id,
            fields=fields,
        )
        return AllocationPeriod.model_validate(response)

    async def get_allocation_periods(
        self,
        allocation_period_ids: list[str],
        fields: Fields = None,
    ) -> dict[str, AllocationPeriod]:
        """
        Get several periods for which places in dormitories are given.

        USOS API: `housing/allocation_periods <https://apps.usos.pwr.edu.pl/developers/api/services/housing/#allocation_periods>`__.

        :param allocation_period_ids: IDs of the allocation periods.
        :param fields: The fields you want to get.
        :return: The periods by ID; those that do not exist are left out.
        """
        response = await self.connection.post(
            "services/housing/allocation_periods",
            allocation_period_ids=allocation_period_ids,
            fields=fields,
        )
        return {
            key: AllocationPeriod.model_validate(value)
            for key, value in response.items()
            if value is not None
        }

    async def get_assignment(
        self,
        assignment_id: str,
        fields: Fields = None,
    ) -> DormitoryAssignment:
        """
        Get a place in a dormitory that was given to a user.

        USOS API: `housing/assignment <https://apps.usos.pwr.edu.pl/developers/api/services/housing/#assignment>`__, scopes: ``dorm_admin``.

        :param assignment_id: ID of the assignment.
        :param fields: The fields you want to get.
        :return: The assignment.
        """
        response = await self.connection.post(
            "services/housing/assignment", assignment_id=assignment_id, fields=fields
        )
        return DormitoryAssignment.model_validate(response)

    async def get_assignments(
        self,
        assignment_ids: list[str],
        fields: Fields = None,
    ) -> dict[str, DormitoryAssignment]:
        """
        Get several places in dormitories that were given to users.

        USOS API: `housing/assignments <https://apps.usos.pwr.edu.pl/developers/api/services/housing/#assignments>`__, scopes: ``dorm_admin``.

        :param assignment_ids: IDs of the assignments.
        :param fields: The fields you want to get.
        :return: The assignments by ID; those that do not exist are left out.
        """
        response = await self.connection.post(
            "services/housing/assignments", assignment_ids=assignment_ids, fields=fields
        )
        return {
            key: DormitoryAssignment.model_validate(value)
            for key, value in response.items()
            if value is not None
        }

    async def get_unused_assignment_ids(
        self,
        allocation_period_id: str,
        dormitory_id: str,
    ) -> list[str]:
        """
        Get the IDs of the places whose users have not moved in yet.

        USOS API: `housing/unused_assignment_ids <https://apps.usos.pwr.edu.pl/developers/api/services/housing/#unused_assignment_ids>`__, scopes: ``dorm_admin``.

        :param allocation_period_id: ID of the allocation period.
        :param dormitory_id: ID of the dormitory.
        :return: The IDs of the assignments.
        """
        response = await self.connection.post(
            "services/housing/unused_assignment_ids",
            allocation_period_id=allocation_period_id,
            dormitory_id=dormitory_id,
        )
        return [str(item) for item in response]

    async def get_residence(
        self,
        residence_id: str,
        fields: Fields = None,
    ) -> DormitoryResidence:
        """
        Get the stay of a user in a room.

        USOS API: `housing/residence <https://apps.usos.pwr.edu.pl/developers/api/services/housing/#residence>`__, scopes: ``dorm_admin``.

        :param residence_id: ID of the residence.
        :param fields: The fields you want to get.
        :return: The residence.
        """
        response = await self.connection.post(
            "services/housing/residence", residence_id=residence_id, fields=fields
        )
        return DormitoryResidence.model_validate(response)

    async def get_residences(
        self,
        residence_ids: list[str],
        fields: Fields = None,
    ) -> dict[str, DormitoryResidence]:
        """
        Get the stays of users in rooms.

        USOS API: `housing/residences <https://apps.usos.pwr.edu.pl/developers/api/services/housing/#residences>`__, scopes: ``dorm_admin``.

        :param residence_ids: IDs of the residences.
        :param fields: The fields you want to get.
        :return: The residences by ID; those that do not exist are left out.
        """
        response = await self.connection.post(
            "services/housing/residences", residence_ids=residence_ids, fields=fields
        )
        return {
            key: DormitoryResidence.model_validate(value)
            for key, value in response.items()
            if value is not None
        }

    async def get_user(
        self,
        user_id: str,
        fields: Fields = None,
    ) -> User:
        """
        Get a user as the administrator of a dormitory.

        USOS API: `housing/dormitory_user <https://apps.usos.pwr.edu.pl/developers/api/services/housing/#dormitory_user>`__, scopes: ``dorm_admin``.

        :param user_id: ID of the user.
        :param fields: The fields you want to get.
        :return: The user.
        """
        response = await self.connection.post(
            "services/housing/dormitory_user", user_id=user_id, fields=fields
        )
        return User.model_validate(response)

    async def get_users(
        self,
        user_ids: list[str],
        fields: Fields = None,
    ) -> dict[str, User]:
        """
        Get several users as the administrator of a dormitory.

        USOS API: `housing/dormitory_users <https://apps.usos.pwr.edu.pl/developers/api/services/housing/#dormitory_users>`__, scopes: ``dorm_admin``.

        :param user_ids: IDs of the users.
        :param fields: The fields you want to get.
        :return: The users by ID; those that do not exist are left out.
        """
        response = await self.connection.post(
            "services/housing/dormitory_users", user_ids=user_ids, fields=fields
        )
        return {
            key: User.model_validate(value)
            for key, value in response.items()
            if value is not None
        }

    async def extend_assignment(
        self,
        assignment_id: str,
        new_expiry_date: datetime,
    ) -> None:
        """
        Give a user more time to move in.

        USOS API: `housing/assignment_extend <https://apps.usos.pwr.edu.pl/developers/api/services/housing/#assignment_extend>`__, scopes: ``dorm_admin``.

        :param assignment_id: ID of the assignment.
        :param new_expiry_date: The last moment for moving in.
        """
        await self.connection.post(
            "services/housing/assignment_extend",
            assignment_id=assignment_id,
            new_expiry_date=new_expiry_date,
        )

    async def check_in(
        self,
        assignment_id: str,
        room_id: str,
        check_in_date: datetime | None = None,
        check_out_date: datetime | None = None,
        resident_type_id: str | None = None,
    ) -> str:
        """
        Register that a user has moved in.

        USOS API: `housing/check_in <https://apps.usos.pwr.edu.pl/developers/api/services/housing/#check_in>`__, scopes: ``dorm_admin``.

        :param assignment_id: ID of the assignment.
        :param room_id: ID of the room.
        :param check_in_date: When the user moves in; now if left out.
        :param check_out_date: When the user is going to move out; the end of the assignment if left out.
        :param resident_type_id: ID of the type of residents; the one of the assignment if left out.
        :return: ID of the residence.
        """
        response = await self.connection.post(
            "services/housing/check_in",
            assignment_id=assignment_id,
            dormroom_id=room_id,
            check_in_date=check_in_date,
            check_out_date=check_out_date,
            resident_type_id=resident_type_id,
        )
        return str(response["residence_id"])

    async def check_out(
        self,
        residence_id: str,
        check_out_date: datetime | None = None,
    ) -> None:
        """
        Register that a user has moved out.

        USOS API: `housing/check_out <https://apps.usos.pwr.edu.pl/developers/api/services/housing/#check_out>`__, scopes: ``dorm_admin``.

        :param residence_id: ID of the residence.
        :param check_out_date: When the user moved out; now if left out.
        """
        await self.connection.post(
            "services/housing/check_out",
            residence_id=residence_id,
            check_out_date=check_out_date,
        )
