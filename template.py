"""Running maximum (example: replace with the problem in your own words).

Given a list of numbers, return a list where each item is the largest
number seen so far.

Approach: walk the list once, keeping the largest value seen.
Time:  O(n), one pass over the list.
Space: O(n) for the output, O(1) extra.
"""

import pytest


def running_max(numbers: list[int]) -> list[int]:
    result = []
    for number in numbers:
        if result and result[-1] > number:
            result.append(result[-1])
        else:
            result.append(number)
    return result


@pytest.mark.parametrize(
    ("numbers", "expected"),
    [
        ([3, 1, 4, 1, 5], [3, 3, 4, 4, 5]),  # typical case
        ([], []),  # edge case: empty input
        ([-2, -5], [-2, -2]),  # edge case: all negative
    ],
)
def test_running_max(numbers, expected):
    assert running_max(numbers) == expected
