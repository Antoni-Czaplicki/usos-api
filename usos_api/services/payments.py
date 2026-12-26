from ..models import BankAccount, Installment, InstallmentPlan, Payment, Remittance
from .base import Fields, Service


class PaymentService(Service):
    """
    Payments of the current user.
    """

    async def get_user_payments(
        self,
        fields: Fields = None,
    ) -> list[Payment]:
        """
        Get everything that the current user has to pay for.

        USOS API: `payments/user_payments <https://apps.usos.pwr.edu.pl/developers/api/services/payments/#user_payments>`__, scopes: ``payments``.

        :param fields: The fields you want to get.
        :return: The payments.
        """
        response = await self.connection.post(
            "services/payments/user_payments", fields=fields
        )
        return [Payment.model_validate(item) for item in response]

    async def get_payment(
        self,
        payment_id: str,
        payment_type: str,
        fields: Fields = None,
    ) -> Payment:
        """
        Get a payment.

        USOS API: `payments/payment <https://apps.usos.pwr.edu.pl/developers/api/services/payments/#payment>`__, scopes: ``payments``.

        :param payment_id: ID of the payment.
        :param payment_type: The type of the payment: ``dormitory``, ``tuition_fee``, ``deposit``, ``interest``,
            ``retake_of_study_period``, ``conditional_promotion``, ``course_registration``, ``course_retake``,
            ``credit_point``, ``token`` or ``others``. Some servers leave ``Payment.type.id`` empty.
        :param fields: The fields you want to get.
        :return: The payment.
        """
        response = await self.connection.post(
            "services/payments/payment", id=payment_id, type=payment_type, fields=fields
        )
        return Payment.model_validate(response)

    async def get_user_remittances(
        self,
        fields: Fields = None,
    ) -> list[Remittance]:
        """
        Get the money that the current user has paid.

        USOS API: `payments/user_remittances <https://apps.usos.pwr.edu.pl/developers/api/services/payments/#user_remittances>`__, scopes: ``payments``.

        :param fields: The fields you want to get.
        :return: The remittances.
        """
        response = await self.connection.post(
            "services/payments/user_remittances", fields=fields
        )
        return [Remittance.model_validate(item) for item in response]

    async def get_remittance(
        self,
        remittance_id: str,
        fields: Fields = None,
    ) -> Remittance:
        """
        Get one remittance.

        USOS API: `payments/remittance <https://apps.usos.pwr.edu.pl/developers/api/services/payments/#remittance>`__, scopes: ``payments``.

        :param remittance_id: ID of the remittance.
        :param fields: The fields you want to get.
        :return: The remittance.
        """
        response = await self.connection.post(
            "services/payments/remittance", id=remittance_id, fields=fields
        )
        return Remittance.model_validate(response)

    async def get_user_accounts(
        self,
    ) -> list[BankAccount]:
        """
        Get the bank accounts for the payments of the current user.

        USOS API: `payments/user_accounts <https://apps.usos.pwr.edu.pl/developers/api/services/payments/#user_accounts>`__, scopes: ``payments``.

        :return: The bank accounts.
        """
        response = await self.connection.post("services/payments/user_accounts")
        accounts = response if isinstance(response, list) else [response]
        return [BankAccount.model_validate(item) for item in accounts]

    async def get_installment_plan(
        self,
        plan_id: str,
    ) -> InstallmentPlan:
        """
        Get a plan of installments.

        USOS API: `payments/installment_plan <https://apps.usos.pwr.edu.pl/developers/api/services/payments/#installment_plan>`__, scopes: ``payments``.

        :param plan_id: ID of the plan.
        :return: The installment plan.
        """
        response = await self.connection.post(
            "services/payments/installment_plan", installment_plan_id=plan_id
        )
        return InstallmentPlan.model_validate(response)

    async def get_installment(
        self,
        plan_id: str,
        number: int,
    ) -> Installment:
        """
        Get one installment of a plan.

        USOS API: `payments/installment <https://apps.usos.pwr.edu.pl/developers/api/services/payments/#installment>`__, scopes: ``payments``.

        :param plan_id: ID of the plan.
        :param number: The number of the installment.
        :return: The installment.
        """
        response = await self.connection.post(
            "services/payments/installment", installment_plan_id=plan_id, number=number
        )
        return Installment.model_validate(response)

    async def choose_installment_plan(
        self,
        payment_id: str,
        plan_id: str,
    ) -> None:
        """
        Choose the plan of installments for a payment.

        USOS API: `payments/choose_installment_plan <https://apps.usos.pwr.edu.pl/developers/api/services/payments/#choose_installment_plan>`__, scopes: ``payments``.

        :param payment_id: ID of the payment.
        :param plan_id: ID of the plan.
        """
        await self.connection.post(
            "services/payments/choose_installment_plan",
            payment_id=payment_id,
            plan_id=plan_id,
        )
