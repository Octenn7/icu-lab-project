import pytest
from vitals import calculate_map, calculate_ward_mean_map
def test_calculate_map():
    assert calculate_map(120,80)==93.3
def test_calculate_map_invalid():
    with pytest.raises(ValueError):
        calculate_map(-10,80)
    with pytest.raises(ValueError):
        calculate_map(80,120)


def test_ward_mean_invalid_map():
    with pytest.raises(ValueError):
        calculate_ward_mean_map([])
    with pytest.raises(ValueError):
            calculate_ward_mean_map([{"sbp":120}])


def test_ward_mean_map():
     assert calculate_ward_mean_map([{"sbp":105,"dbp":75},{"sbp":135,"dbp":90}])==95.0
      