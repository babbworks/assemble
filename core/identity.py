"""Which device made a record, checkably."""
from core import ed25519
from core.submit import canonical


def public_key_hex(secret):
    return ed25519.public_key(secret).hex()


def sign_record(secret, record):
    return ed25519.sign(secret, canonical(record)).hex()


def verify_record(public_hex, record, signature_hex):
    try:
        public = bytes.fromhex(public_hex)
        signature = bytes.fromhex(signature_hex)
    except (ValueError, TypeError):
        return False
    return ed25519.verify(public, canonical(record), signature)
