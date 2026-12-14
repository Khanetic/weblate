# Copyright © Michal Čihař <michal@weblate.org>
#
# SPDX-License-Identifier: GPL-3.0-or-later

from __future__ import annotations

from functools import wraps
from typing import TYPE_CHECKING

from django.conf import settings
from django.contrib.auth.decorators import login_not_required

if TYPE_CHECKING:
    from collections.abc import Awaitable, Callable

    from django.http import HttpResponseBase


def disable_for_loaddata(
    signal_handler: Callable[..., object],
) -> Callable[..., None]:
    """Turn off signal handlers when loading fixture data."""

    @wraps(signal_handler)
    def wrapper(*args: object, **kwargs: object) -> None:
        if kwargs.get("raw"):
            return
        signal_handler(*args, **kwargs)

    return wrapper


def engage_login_not_required[
    ViewT: Callable[..., HttpResponseBase | Awaitable[HttpResponseBase]]
](view_func: ViewT) -> ViewT:
    """Apply @login_not_required only if engage page should be public."""
    # Apply login_not_required when login is required but the engage page is public
    if settings.REQUIRE_LOGIN and settings.PUBLIC_ENGAGE:
        return login_not_required(view_func)
    return view_func
