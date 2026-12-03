# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Anibal Edelberto Amiot
# Écrit à la demande de l'auteur ; l'IA n'est ni auteur ni co-auteur.
"""Generator-backed order-18 and order-30 frames, for cross 1 and group I."""
from functools import lru_cache
from hashlib import sha256

import numpy as np
from dossier47 import parites3
from dossier47.verify_general import assemble, geometry, source
from geo_pad_protocol import Receiver, Sender


@lru_cache(maxsize=2)
class LargeAlphabet:
    def __init__(self, order):
        if order not in (18, 30):
            raise ValueError("expected order 18 or 30")
        t = order // 6
        self.figure = geometry(t, 1)
        _, checks, generators = parites3.matrix(t, 1)
        self.generators = np.array(generators, dtype=np.uint8)
        self.width, self.q = self.generators.shape
        pivots = set(parites3.rref(checks)[1])
        self.free = [i for i in range(self.q) if i not in pivots]
        assert np.array_equal(self.generators[:, self.free], np.eye(self.width))
        self.side = 2 * order
        self.base = self.render(np.zeros(self.q, dtype=np.uint8))
        self.copies = []
        for i in range(self.q):
            bit = np.zeros(self.q, dtype=np.uint8)
            bit[i] = 1
            changed = np.flatnonzero(self.render(bit) != self.base)
            assert len(changed) == 32
            self.copies.append(changed)
        assert sorted(np.concatenate(self.copies)) == list(np.flatnonzero(self.base != 2))
        phase = np.roll(self.base.reshape(self.side, self.side), (order, order), (0, 1))
        swap = np.array([1, 0, 2], dtype=np.uint8)
        assert np.array_equal(phase.ravel(), swap[self.base])
        assert np.array_equal(self.render(np.ones(self.q, dtype=np.uint8)), swap[self.base])
        for i, positions in enumerate(self.copies):
            bit = np.zeros(self.q, dtype=np.uint8)
            bit[i] = 1
            grid = self.render(bit).reshape(self.side, self.side)
            assert np.array_equal(np.roll(grid, (order, order), (0, 1)), swap[grid])
            assert np.all(self.render(bit)[positions] == swap[self.base[positions]])
        unit_weights = self.generators.sum(axis=1)
        assert min(unit_weights) == 1
        data = (self.base.tobytes() + self.generators.tobytes()
                + np.asarray(self.copies, dtype=">u2").tobytes())
        self.identifier = f"ansate-{order}-cross1-I-v1-" + sha256(data).hexdigest()

    def render(self, local_bits):
        return assemble(source(self.figure, local_bits, 1), 1).ravel()

    def __contains__(self, word):
        return type(word) is int and 0 <= word < 1 << self.width

    def __getitem__(self, word):
        if word not in self:
            raise KeyError(word)
        bits = np.array([(word >> i) & 1 for i in range(self.width)], dtype=np.uint8)
        return self.render(bits @ self.generators % 2).tobytes()

    def decode(self, grid):
        if not isinstance(grid, bytes) or len(grid) != self.side**2:
            raise ValueError("invalid grid")
        received = np.frombuffer(grid, dtype=np.uint8)
        if np.any(received > 2):
            raise ValueError("invalid tint")
        bits = np.array([np.count_nonzero(received[p] == 1-self.base[p]) >= 17
                         for p in self.copies], dtype=np.uint8)
        bits ^= bits[0]
        word = sum(int(bits[j]) << i for i, j in enumerate(self.free))
        canonical = np.frombuffer(self[word], dtype=np.uint8)
        if min(np.count_nonzero(received != canonical),
               np.count_nonzero(received != np.array([1, 0, 2])[canonical])) > 15:
            raise ValueError("outside correction radius")
        return word


class LargeFrame:
    def __init__(self, order, key, pool, registry):
        self.code = LargeAlphabet(order)
        if key.key_id != pool.key_id or any(w not in self.code for w in pool.masks):
            raise ValueError("invalid mask pool")
        self.count = (128 + self.code.width - 1) // self.code.width
        self.padding = self.count*self.code.width - 128
        self.sender = Sender(key, pool, self.code.identifier, self.code, registry)
        self.receiver = Receiver(key, pool, self.code.identifier, None, self.code,
                                 registry=registry, decoder=self.code.decode)

    def send(self, payload):
        if not isinstance(payload, bytes) or len(payload) != 16:
            raise ValueError("expected 16 bytes")
        width = self.code.width
        number = int.from_bytes(payload, "big") << self.padding
        return self.sender.send([(number >> (width*i)) & ((1 << width)-1)
                                 for i in reversed(range(self.count))])

    def receive(self, packet):
        if len(packet["grids"]) != self.count:
            return None
        words = self.receiver.receive(packet)
        if words is None:
            return None
        number = 0
        for word in words:
            number = (number << self.code.width) | word
        if number & ((1 << self.padding)-1):
            return None
        return (number >> self.padding).to_bytes(16, "big")
