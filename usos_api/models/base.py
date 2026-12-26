from typing import Annotated, Any, ClassVar, Generic, TypeVar

from pydantic import (
    AliasChoices,
    BaseModel,
    ConfigDict,
    Field,
    ValidatorFunctionWrapHandler,
    WrapValidator,
    model_validator,
)

T = TypeVar("T")


class USOSModel(BaseModel):
    """
    Base class of the objects returned by the USOS API.

    Every field can be None: you get only the fields you have asked for, and the API leaves out what the user may not
    see. Fields that this library does not know are ignored.
    """

    # Some servers send an ID as a number, although the reference says that all IDs are text.
    model_config = ConfigDict(coerce_numbers_to_str=True)

    #: The API methods (or ``method.field`` for a nested object) that describe the fields, see ``scripts/reference.py``.
    described_by: ClassVar[tuple[str, ...]] = ()

    @model_validator(mode="before")
    @classmethod
    def _use_default_for_null(cls, data: Any) -> Any:
        """Read null as an empty list where the default is an empty list."""
        if not isinstance(data, dict):
            return data
        return {
            name: value
            for name, value in data.items()
            if value is not None
            or name not in cls.model_fields
            or cls.model_fields[name].default is None
        }


def _keep_other_values(value: Any, handler: ValidatorFunctionWrapHandler) -> Any:
    try:
        return handler(value)
    except ValueError:
        return value


#: The type of a field for which the reference gives no exact type. ``Unconfirmed[int]`` is most likely an ``int``;
#: a value that is something else is kept as it came, so that the rest of the answer can still be used.
Unconfirmed = Annotated[T, WrapValidator(_keep_other_values)]

#: One of the known values, or the text itself if a server sends a value that is new.
OrText = Annotated[T | str, Field(union_mode="left_to_right")]


class Page(USOSModel, Generic[T]):
    """
    A part of a longer list. Ask for the next part with a higher ``start``, as long as ``next_page`` is true.
    """

    described_by = ("progs/search", "news/search")

    items: list[T] = Field(default=[], validation_alias=AliasChoices("items", "users"))
    next_page: bool | None = None
    total: int | None = None
