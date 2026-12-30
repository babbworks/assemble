"""Ed25519 (RFC 8032), standard library only.

Copied on 2026-12-30 from babbworks/stream e3bdc6e,
kernel/v0.1c/app/bonjour_identity.py, so the two verify alike. Not constant
time: for a station checking signatures, not for guarding a shared service.
"""
from __future__ import annotations

import hashlib


class KeyError_(ValueError):
    """A key or point that is not valid."""


_Q = 2 ** 255 - 19
_L = 2 ** 252 + 27742317777372353535851937790883648493
_D = (-121665 * pow(121666, _Q - 2, _Q)) % _Q
_I = pow(2, (_Q - 1) // 4, _Q)


def _xrecover(y: int) -> int:
    xx = (y * y - 1) * pow(_D * y * y + 1, _Q - 2, _Q) % _Q
    x = pow(xx, (_Q + 3) // 8, _Q)
    if (x * x - xx) % _Q != 0:
        x = (x * _I) % _Q
    if x % 2 != 0:
        x = _Q - x
    return x


_BY = (4 * pow(5, _Q - 2, _Q)) % _Q
_BX = _xrecover(_BY)
_B = (_BX, _BY)


def _to_ext(p):
    x, y = p
    return x, y, 1, x * y % _Q


def _ext_add(p, q):
    # Extended coordinates (Hisil et al.), a = -1: no inversions in
    # the ladder, so pure-Python verification stays fast enough for
    # the Writer preview/confirm path.
    x1, y1, z1, t1 = p
    x2, y2, z2, t2 = q
    a = (y1 - x1) * (y2 - x2) % _Q
    b = (y1 + x1) * (y2 + x2) % _Q
    c = 2 * _D * t1 * t2 % _Q
    d = 2 * z1 * z2 % _Q
    e, f, g, h = b - a, d - c, d + c, b + a
    return e * f % _Q, g * h % _Q, f * g % _Q, e * h % _Q


def _ext_double(p):
    x, y, z, _t = p
    a = x * x % _Q
    b = y * y % _Q
    c = 2 * z * z % _Q
    d = -a % _Q
    e = ((x + y) * (x + y) - a - b) % _Q
    g = (d + b) % _Q
    f = (g - c) % _Q
    h = (d - b) % _Q
    return e * f % _Q, g * h % _Q, f * g % _Q, e * h % _Q


def _scalarmult(p, e: int):
    result = (0, 1, 1, 0)
    addend = _to_ext(p)
    while e:
        if e & 1:
            result = _ext_add(result, addend)
        addend = _ext_double(addend)
        e >>= 1
    x, y, z, _t = result
    zinv = pow(z, _Q - 2, _Q)
    return x * zinv % _Q, y * zinv % _Q


def _edwards(p, q):
    x, y, z, _t = _ext_add(_to_ext(p), _to_ext(q))
    zinv = pow(z, _Q - 2, _Q)
    return x * zinv % _Q, y * zinv % _Q


def _encode_point(p) -> bytes:
    x, y = p
    bits = [(y >> i) & 1 for i in range(255)] + [x & 1]
    return bytes(sum(bits[i * 8 + j] << j for j in range(8))
                 for i in range(32))


def _decode_point(data: bytes):
    if len(data) != 32:
        raise KeyError_("public key must be 32 bytes")
    y = int.from_bytes(data, "little") & ((1 << 255) - 1)
    sign = data[31] >> 7
    if y >= _Q:
        raise KeyError_("public key point out of range")
    x = _xrecover(y)
    if x & 1 != sign:
        x = _Q - x
    # On-curve check: -x^2 + y^2 = 1 + d x^2 y^2 (mod q).
    if (-x * x + y * y - 1 - _D * x * x * y * y) % _Q != 0:
        raise KeyError_("public key is not on the curve")
    return x, y


def _hint(data: bytes) -> int:
    return int.from_bytes(hashlib.sha512(data).digest(), "little")


def _secret_expand(seed: bytes):
    if len(seed) != 32:
        raise KeyError_("secret seed must be 32 bytes")
    h = hashlib.sha512(seed).digest()
    a = int.from_bytes(h[:32], "little")
    a &= (1 << 254) - 8
    a |= 1 << 254
    return a, h[32:]


def public_key(seed: bytes) -> bytes:
    a, _ = _secret_expand(seed)
    return _encode_point(_scalarmult(_B, a))


def sign(seed: bytes, message: bytes) -> bytes:
    a, prefix = _secret_expand(seed)
    public = _encode_point(_scalarmult(_B, a))
    r = _hint(prefix + message) % _L
    r_point = _encode_point(_scalarmult(_B, r))
    s = (r + _hint(r_point + public + message) * a) % _L
    return r_point + s.to_bytes(32, "little")


def verify(public_key: bytes, message: bytes, signature: bytes) -> bool:
    if len(signature) != 64:
        return False
    try:
        a_point = _decode_point(public_key)
        r_point = _decode_point(signature[:32])
    except KeyError_:
        return False
    s = int.from_bytes(signature[32:], "little")
    if s >= _L:
        return False
    h = _hint(signature[:32] + public_key + message) % _L
    return _scalarmult(_B, s) == _edwards(r_point, _scalarmult(a_point, h))


# --- Claim construction and verification ----------------------------------
