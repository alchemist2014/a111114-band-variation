"""Finite check of band variation for the exact prime ratio p_n/pi(n)."""
from bisect import bisect_right
from math import isqrt

MAX_INDEX = 1_000_000
SIEVE_LIMIT = 16_000_000
HEIGHTS = (100, 125, 150, 175, 200)
SCALE = 10**12


def main():
    flags = bytearray([1]) * (SIEVE_LIMIT + 1)
    flags[0:2] = bytes(2)
    for p in range(2, isqrt(SIEVE_LIMIT) + 1):
        if flags[p]:
            flags[p*p::p] = bytes((SIEVE_LIMIT - p*p) // p + 1)
    primes = [i for i, prime in enumerate(flags) if prime]
    assert len(primes) >= MAX_INDEX + 1

    # Compute inclusive pi by streaming. An independent binary search checks
    # the denominator at the first and last endpoint of every included step.
    counts = {y: [0, 0, 0, None, None] for y in HEIGHTS}
    denominator = 1
    for n in range(2, MAX_INDEX + 1):
        next_denominator = denominator + flags[n+1]
        p, next_p = primes[n-1], primes[n]
        y, rem = divmod(p, denominator)
        if (y in counts and rem and
                y*next_denominator < next_p < (y+1)*next_denominator):
            assert bisect_right(primes, n) == denominator
            assert bisect_right(primes, n+1) == next_denominator
            record = counts[y]
            record[0] += 1
            if record[3] is None:
                record[3] = n
            record[4] = n
            drop = p*next_denominator - next_p*denominator
            if drop > 0:
                assert flags[n+1]
                record[1] += 1
                record[2] += SCALE*drop // (denominator*next_denominator)
        denominator = next_denominator

    print('height,eligible_steps,down_steps,first_index,last_index,lower_scaled,upper_scaled')
    for y, (steps, down, scaled, first, last) in counts.items():
        print(f'{y},{steps},{down},{first},{last},{scaled},{scaled+down}')


if __name__ == '__main__':
    main()
