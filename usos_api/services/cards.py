from ..models import Card, CardData, MobileCard, MobileCardOrder
from .base import Fields, Service


class CardService(Service):
    """
    ID cards of the current user, also those in the mObywatel application.
    """

    async def get_cards(
        self,
    ) -> list[Card]:
        """
        Get the valid ID cards of the current user.

        USOS API: `cards/user <https://apps.usos.pwr.edu.pl/developers/api/services/cards/#user>`__, scopes: ``cards``.

        :return: The cards.
        """
        response = await self.connection.post("services/cards/user")
        return [Card.model_validate(item) for item in response]

    async def get_mobile_card(
        self,
        fields: Fields = None,
    ) -> MobileCard:
        """
        Get the student card in the mObywatel application and what the user can do with it.

        USOS API: `cards/mcard2 <https://apps.usos.pwr.edu.pl/developers/api/services/cards/#mcard2>`__, scopes: ``cards``.

        :param fields: The fields you want to get.
        :return: The mobile card.
        """
        response = await self.connection.post("services/cards/mcard2", fields=fields)
        return MobileCard.model_validate(response)

    async def get_mobile_card_order(
        self,
        order_id: str,
        fields: Fields = None,
    ) -> MobileCardOrder:
        """
        Get an order of a student card for the mObywatel application.

        USOS API: `cards/mcard_order2 <https://apps.usos.pwr.edu.pl/developers/api/services/cards/#mcard_order2>`__, scopes: ``cards``.

        :param order_id: ID of the order.
        :param fields: The fields you want to get.
        :return: The mobile card order.
        """
        response = await self.connection.post(
            "services/cards/mcard_order2", order_id=order_id, fields=fields
        )
        return MobileCardOrder.model_validate(response)

    async def order_mobile_card(
        self,
    ) -> bool:
        """
        Order a student card for the mObywatel application.

        USOS API: `cards/make_mcard_order <https://apps.usos.pwr.edu.pl/developers/api/services/cards/#make_mcard_order>`__, scopes: ``cards``.

        :return: True if the order was accepted.
        """
        response = await self.connection.post("services/cards/make_mcard_order")
        return bool(response["success"])

    async def revoke_mobile_card(
        self,
        order_id: str,
    ) -> bool:
        """
        Revoke a student card in the mObywatel application or its order.

        USOS API: `cards/revoke_mcard <https://apps.usos.pwr.edu.pl/developers/api/services/cards/#revoke_mcard>`__, scopes: ``cards``.

        :param order_id: ID of the order.
        :return: True if it was revoked.
        """
        response = await self.connection.post(
            "services/cards/revoke_mcard", order_id=order_id
        )
        return bool(response["success"])

    async def get_cards_data(
        self,
        fields: Fields = None,
    ) -> list[CardData]:
        """
        Get what is written on the chips of all student cards of the current user, also of those that are not valid any more.

        The Wrocław Tech server allows every field only to applications with administrative rights.

        USOS API: `cards/user_cards <https://apps.usos.pwr.edu.pl/developers/api/services/cards/#user_cards>`__, scopes: ``cards``.

        :param fields: The fields you want to get.
        :return: The data of the cards.
        """
        response = await self.connection.post(
            "services/cards/user_cards", fields=fields
        )
        return [CardData.model_validate(item) for item in response]
