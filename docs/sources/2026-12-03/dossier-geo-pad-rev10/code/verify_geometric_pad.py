# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Anibal Edelberto Amiot
"""Exhaustive checks of the four profiles in Table 4 (Python 3.10+)."""
import sys
from collections import Counter
from itertools import combinations

from results import finish

PROFILES = ((0, 6), (2, 5), (4, 4), (6, 3))


def verify(short, long, representatives=False):
    unit_count = short + long
    short_bits = (1 << short) - 1
    code = [word for word in range(1 << unit_count)
            if (word & short_bits).bit_count() % 2 == 0]

    if representatives:
        code = [word for word in code if word < 1 << (unit_count - 1)]

    def distance(left, right):
        difference = left ^ right
        return 8 * (difference & short_bits).bit_count() + 16 * (
            difference >> short).bit_count()

    expected = Counter(dict.fromkeys(code, 1))
    for message in code:
        outputs = Counter()
        for mask in code:
            ciphertext = message ^ mask
            outputs[ciphertext] += 1
            assert (ciphertext ^ mask) == message
        assert outputs == expected, (short, long, message)
    minimum = min(distance(a, b) for a, b in combinations(code, 2))
    assert minimum == 16
    print(f'{short} × 8 + {long} × 16: {len(code)} words, '
          f'{len(code)**2} message/mask pairs, minimum distance {minimum}')
    return len(code), len(code) ** 2, minimum


if __name__ == '__main__':
    results = {}
    for label, representatives, expected in (
        ('full_code', False, 90112), ('representative_code', True, 22528)
    ):
        print(label)
        profiles = {}
        for short, long in PROFILES:
            words, pairs, minimum = verify(short, long, representatives)
            profiles[f'{short}x8+{long}x16'] = {
                'words': words, 'pairs': pairs, 'min_distance': minimum
            }
        total = sum(p['pairs'] for p in profiles.values())
        assert total == expected
        print(f'{label}: {total} message/mask pairs')
        results[label] = {'profiles': profiles, 'total_pairs': total}
    finish('verify_geometric_pad', results, sys.argv)
