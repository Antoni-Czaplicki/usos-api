from datetime import date


from .base import USOSModel
from .lang_dict import LangDict


class Term(USOSModel):
    described_by = ("terms/term",)

    id: str | None = None
    order_key: float | None = (
        None  # An integer in the reference, but not on all servers
    )
    name: LangDict | None = None
    start_date: date | None = None
    end_date: date | None = None
    finish_date: date | None = None
    is_active: bool | None = None

    @property
    def is_ongoing(self) -> bool:
        """
        Check if the term is currently active.
        """
        if not (self.is_active and self.start_date and self.finish_date):
            return False
        return self.start_date <= date.today() <= self.finish_date
