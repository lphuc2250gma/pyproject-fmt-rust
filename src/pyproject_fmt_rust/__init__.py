"""Format your pyproject.toml."""

from __future__ import annotations

from collections.abc import Callable

from ._lib import Settings as _Settings
from ._lib import format_toml as _format_toml

Settings: type[_Settings] = _Settings
format_toml: Callable[[str, _Settings], str] = _format_toml

__all__ = [
    "Settings",
    "format_toml",
]
