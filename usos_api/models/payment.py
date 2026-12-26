from datetime import datetime

from .programme import Faculty
from .user import User
from .base import Unconfirmed, USOSModel
from .lang_dict import LangDict


class Currency(USOSModel):
    """
    Class representing a currency.
    """

    described_by = ("payments/payment.currency", "payments/remittance.currency")

    id: str | None = None  # For example PLN
    name: LangDict | None = None


class PaymentType(USOSModel):
    """
    Class representing the reason for a payment, for example a fee for studies.
    """

    described_by = ("payments/payment.type",)

    id: str | None = None  # Some servers leave it empty
    description: LangDict | None = None


class Installment(USOSModel):
    """
    Class representing an installment of a payment.
    """

    described_by = ("payments/installment",)

    amount: Unconfirmed[float] | None = None
    payment_date: Unconfirmed[datetime] | None = None
    description: LangDict | None = None
    installment_plan_id: str | None = None
    number: Unconfirmed[int] | None = None


class InstallmentPlan(USOSModel):
    """
    Class representing a plan of installments for a payment.
    """

    described_by = ("payments/installment_plan",)

    id: str | None = None
    is_default: bool | None = None
    currency: Unconfirmed[Currency] | None = None
    installments: list[Installment] | None = None


class Payment(USOSModel):
    """
    Class representing something that a user has to pay for.
    """

    described_by = ("payments/payment",)

    id: Unconfirmed[str] | None = None
    user: User | None = None
    saldo_amount: Unconfirmed[float] | None = None
    chosen_installment_plan: InstallmentPlan | None = None
    who_chose_plan: User | None = None
    date_of_plan_choice: Unconfirmed[datetime] | None = None
    available_installment_plans: list[InstallmentPlan] | None = None
    type: PaymentType | str | None = None
    description: LangDict | None = None
    state: str | None = None
    account_number: Unconfirmed[str] | None = None
    payment_deadline: Unconfirmed[datetime] | None = None
    bonus_deadline: Unconfirmed[datetime] | None = None
    bonus_amount: Unconfirmed[float] | None = None
    has_bonus: Unconfirmed[bool] | None = None
    interest: Unconfirmed[float] | None = None
    total_amount: Unconfirmed[float] | None = None
    currency: Unconfirmed[Currency] | None = None
    faculty: Unconfirmed[Faculty] | None = None
    default_choice_date: Unconfirmed[datetime] | None = None
    debt_type: str | None = None


class Remittance(USOSModel):
    """
    Class representing money that a user has paid.
    """

    described_by = ("payments/remittance",)

    id: str | None = None
    user: User | None = None
    remaining: Unconfirmed[float] | None = None
    description: Unconfirmed[LangDict] | None = None
    amount: Unconfirmed[float] | None = None
    status: Unconfirmed[str] | None = None
    is_settled: Unconfirmed[bool] | None = None
    date: Unconfirmed[datetime] | None = None
    currency: Unconfirmed[Currency] | None = None
    faculty: Unconfirmed[Faculty] | None = None


class BankAccount(USOSModel):
    """
    Class representing a bank account for the payments of a user.
    """

    described_by = ("payments/user_accounts",)

    account_number: Unconfirmed[str] | None = None
    account_owner: Unconfirmed[str] | None = None
    name: Unconfirmed[str] | None = None
    title_prefix: Unconfirmed[str] | None = None
    faculty: Unconfirmed[Faculty] | None = None
    currency: Unconfirmed[Currency] | None = None
    swift: Unconfirmed[str] | None = None
