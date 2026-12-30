"""Stable ids: a thing is named by the record that created it.

A thing made on a device is named by the device's own record, which carries
the device id and its counter, so the id is fixed before the station sees it
and two identical entries still differ.
"""
from core.submit import canonical, tagged_digest


def origin_id(origin):
    if not isinstance(origin, dict) or not isinstance(origin.get("device"), str) \
            or not origin["device"] or type(origin.get("counter")) is not int \
            or origin["counter"] < 0:
        raise ValueError("origin needs a device and a counter")
    return tagged_digest(canonical(origin))
