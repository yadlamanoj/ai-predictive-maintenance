
from app import classify_temperature


def test_normal_temperature():
    assert classify_temperature(65) == "NORMAL"


def test_high_temperature():
    assert classify_temperature(95) == "WARNING"


def test_boundary_temperature():
    assert classify_temperature(80) == "WARNING"


def test_below_boundary_temperature():
    assert classify_temperature(79) == "NORMAL"
