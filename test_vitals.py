import pytest
from vitals import calculate_map
def test_calculate_map():
    assert calculate_map(120,80)==93.3
def test_calculate_map_invalid():
    with pytest.raises(ValueError):
        calculate_map(-10,80)
    with pytest.raises(ValueError):
        calculate_map(80,120)


 