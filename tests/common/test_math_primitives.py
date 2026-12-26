import math

import pytest

from src.common.math.math_primitives import normalize_pair


@pytest.mark.parametrize(
    ("a", "b", "expected"),
    [
        (math.inf, 1.0, (1.0, 0.0)),
        (1.0, math.inf, (0.0, 1.0)),
        (math.inf, math.inf, (0.5, 0.5)),
    ],
)
def test_normalize_pair_handles_positive_infinity(a, b, expected):
    assert normalize_pair(a, b) == expected
