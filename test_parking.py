
import pytest
from parking import manage_parking


@pytest.mark.parametrize(
    "capacity, vehicles, expected",
    [
        (5, ["CAR001"], 4),
        (3, ["CAR001", "CAR002"], 1),
        (3, ["CAR001", "CAR002", "CAR003"], 0),
        (2, ["CAR001", "CAR002", "CAR003"], 0),
        (3, ["CAR001", "CAR001"], 2),
        (5, [], 5),
        (1, ["CAR001"], 0),
    ],
    ids=[
        "single_vehicle",
        "multiple_vehicles",
        "exact_capacity",
        "capacity_exceeded",
        "duplicate_vehicle",
        "empty_parking",
        "single_space",
    ],
)
def test_manage_parking(capacity, vehicles, expected):
    assert manage_parking(capacity, vehicles) == expected


@pytest.mark.parametrize("capacity", [0, -1])
def test_invalid_capacity(capacity):
    with pytest.raises(ValueError):
        manage_parking(capacity, [])
