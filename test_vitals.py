import pytest
from vitals import calculate_map, calculate_ward_mean_map,get_unique_patient_ids,find_missing_vitals_patients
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



def test_get_unique_patient_ids_duplicates():
     patient_id=[{"patient_id": "P01"}, {"patient_id": "P02"}, {"patient_id": "P01"}]
     assert get_unique_patient_ids(patient_id)=={"P01","P02"}

def test_get_unique_patient_ids_invalid():
     with pytest.raises(ValueError):
           get_unique_patient_ids([{"Patient_id":"P01"}])
     with pytest.raises(ValueError):
           get_unique_patient_ids([{"patient_id": ""}])


def test_find_missing_vitals_patients():
        admitted_ids={"P01","P02","P03"}
        recorded_ids={"P01","P02"}
        assert find_missing_vitals_patients(admitted_ids,recorded_ids)=={"P03"}