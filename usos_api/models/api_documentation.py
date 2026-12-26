from .base import Unconfirmed, USOSModel
from typing import Any


class AuthOptions(USOSModel):
    described_by = ("apiref/method.auth_options",)

    consumer: str | None = None
    token: str | None = None
    administrative_only: bool | None = None
    ssl_required: bool | None = None
    scopes: list[str] | None = None


class Argument(USOSModel):
    described_by = ("apiref/method.arguments",)

    name: str | None = None
    is_required: bool | None = None
    is_deprecated: bool | None = None
    default_value: Any | None = None
    description: str | None = None


class ResultField(USOSModel):
    described_by = ("apiref/method.result_fields",)

    name: str | None = None
    description: str | None = None
    is_primary: bool | None = None
    is_secondary: bool | None = None


class DeprecatedInfo(USOSModel):
    described_by = ("apiref/method.deprecated",)

    deprecated_by: str | None = None
    present_until: Unconfirmed[str] | None = None


class APIMethodInfo(USOSModel):
    described_by = ("apiref/method",)

    name: str | None = None
    short_name: str | None = None
    description: str | None = None
    brief_description: str | None = None
    ref_url: str | None = None
    auth_options: AuthOptions | None = None
    scopes: list[str] | None = None
    arguments: list[Argument] | None = None
    returns: str | None = None
    errors: str | None = None
    result_fields: list[ResultField] | None = None
    beta: bool | None = None
    deprecated: DeprecatedInfo | None = None
    admin_access: bool | None = None
    is_internal: bool | None = None


class APIMethodIndexItem(USOSModel):
    described_by = ("apiref/method_index",)

    name: str | None = None
    brief_description: str | None = None


class APIModuleInfo(USOSModel):
    described_by = ("apiref/module",)

    name: str | None = None
    title: str | None = None
    brief_description: str | None = None
    description: str | None = None
    submodules: list[str] | None = None
    methods: list[str] | None = None
    beta: bool | None = None


class ScopeInfo(USOSModel):
    described_by = ("apiref/scopes",)

    key: str | None = None
    developers_description: str | None = None
