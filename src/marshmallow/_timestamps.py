"""Timestamp helpers with microsecond precision."""

from __future__ import annotations

import datetime as dt
import typing

from marshmallow.utils import is_aware

_EPOCH = dt.datetime(1970, 1, 1, tzinfo=dt.UTC)


def from_timestamp_us(value: typing.Any) -> dt.datetime:
    if value is True or value is False:
        raise ValueError("Not a valid POSIX timestamp")
    value = int(value)
    if value < 0:
        raise ValueError("Not a valid POSIX timestamp")
    try:
        return (_EPOCH + dt.timedelta(microseconds=value)).replace(tzinfo=None)
    except OverflowError as exc:
        raise ValueError("Timestamp is too large") from exc


def timestamp_us(value: dt.datetime) -> int:
    if not is_aware(value):
        value = value.replace(tzinfo=dt.UTC)
    delta = value - _EPOCH
    return (delta.days * 86400 + delta.seconds) * 1000000 + delta.microseconds
