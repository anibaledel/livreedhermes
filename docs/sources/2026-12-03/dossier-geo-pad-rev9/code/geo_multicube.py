# SPDX-License-Identifier: AGPL-3.0-only
"""Fixed 128-bit frames over a public alphabet of 1024 geometric forms."""
from contextlib import redirect_stdout
from functools import lru_cache
from hashlib import sha256
from io import StringIO

from audit297 import audit
from geo_core import geometric_code, pack
from geo_pad_protocol import Receiver, Sender

WORD_BITS = 10
MASK = (1 << WORD_BITS) - 1
FRAME_GRIDS = 13
PAYLOAD_BYTES = 16


@lru_cache(maxsize=1)
def alphabet():
    with redirect_stdout(StringIO()):
        grids = [
            grid
            for placement in (11, 0)
            for record in audit(placement)[0]
            for _, grid in sorted(geometric_code(placement, record).items())
        ]
    assert len(grids) == len(set(grids)) == 1760
    selected = tuple(grids[:1 << WORD_BITS])
    identifier = "multi-cube-10-v1-" + sha256(b"".join(selected)).hexdigest()
    return identifier, selected


def encode_payload(payload):
    if not isinstance(payload, bytes) or len(payload) != PAYLOAD_BYTES:
        raise ValueError("expected a 16-byte payload")
    value = int.from_bytes(payload, "big") << 2
    return tuple((value >> (WORD_BITS*i)) & MASK for i in reversed(range(FRAME_GRIDS)))


def decode_payload(words):
    if len(words) != FRAME_GRIDS or any(type(w) is not int or not 0 <= w <= MASK for w in words):
        raise ValueError("invalid frame")
    value = 0
    for word in words:
        value = (value << WORD_BITS) | word
    if value & 3:
        raise ValueError("invalid frame padding")
    return (value >> 2).to_bytes(PAYLOAD_BYTES, "big")


class MultiCubeSender:
    def __init__(self, key, pool, registry=None):
        identifier, grids = alphabet()
        self.sender = Sender(key, pool, identifier, dict(enumerate(grids)), registry)

    def send(self, payload):
        return self.sender.send(encode_payload(payload))


class MultiCubeReceiver:
    def __init__(self, key, pool, registry=None):
        identifier, grids = alphabet()
        code = {i: pack(grid) for i, grid in enumerate(grids)}
        self.receiver = Receiver(key, pool, identifier, code, dict(enumerate(grids)),
                                 registry=registry)

    def receive(self, packet):
        if len(packet["grids"]) != FRAME_GRIDS:
            return None
        words = self.receiver.receive(packet)
        if words is None:
            return None
        try:
            return decode_payload(words)
        except ValueError:
            return None
