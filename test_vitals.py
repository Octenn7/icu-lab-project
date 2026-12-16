import pytest
from vitals import calculate_map, calculate_ward_mean_map,get_unique_patient_ids,find_missing_vitals_patients,load_vitals_csv,load_vitals_csv_safe 
from vitals import export_quarantine_csv,export_shift_report_json
from vitals import PatientVitals,get_api_key
import json


def test_get_api_key_missing(monkeypatch):
      monkeypatch.delenv("HOSPITAL_API_KEY",raising=False)
      with pytest.raises(ValueError):
           get_api_key()




def test_patient_vitals_valid():
     patient_vitals=PatientVitals('P01', 120.0 , 80.0)
     assert patient_vitals.patient_id =="P01"
     assert patient_vitals.sbp==120.0
     assert patient_vitals.map_score()==93.3


def test_patient_vitals_invalid():
     with pytest.raises(ValueError):
          PatientVitals("",120.0,80.0)
     with pytest.raises(ValueError):
          PatientVitals("P02",80.0,120.0)



def test_export_quarantine_csv(tmp_path):
     out_file= tmp_path / "quarantine.csv"
     export_quarantine_csv([{"patient_id":"P02","sbp":"N/A","dbp":"70"}], str(out_file))
     content=out_file.read_text(encoding="utf-8")
     assert "patient_id,sbp,dbp" in content
     assert "P02,N/A,70" in content

def test_export_shift_report_json(tmp_path):
     out_file = tmp_path / "report.json"
     report = {"ward_mean_map":95.0, "quarantined_count":2,"missing_ids":["P03"]}
     export_shift_report_json(report, str(out_file))
     loaded=json.loads(out_file.read_text(encoding="utf-8"))
     assert loaded==report

def test_load_vitals_csv_safe_mixed(tmp_path):
     csv_file=tmp_path / "vitals.csv"
     csv_file.write_text("patient_id,sbp,dbp\nP01,120,80\nP02,N/A,70\nP03,80,120")
     valid,quarantined=load_vitals_csv_safe(str(csv_file))
     assert len(valid)==1
     assert len(quarantined)==2
     assert valid[0]["patient_id"]=="P01"

def test_load_vitals_csv_safe_all_valid(tmp_path):
      csv_file=tmp_path / "vitals.csv"
      csv_file.write_text("patient_id,sbp,dbp\nP01,120,80\nP02,110,70\n")
      valid,quarantined=load_vitals_csv_safe(str(csv_file))
      assert len(valid)==2
      assert len(quarantined)==0

def test_load_vitals_csv(tmp_path):
     csv_file=tmp_path / "vitals.csv"
     csv_file.write_text("patient_id,sbp,dbp\nP01,120,80\nP02,110,70\n")
     assert load_vitals_csv(str(csv_file))==[{"patient_id":"P01","sbp":120.0,"dbp":80.0},{"patient_id":"P02","sbp":110.0,"dbp":70.0}]

def test_load_vitals_csv_invalid(tmp_path):
     csv_file=tmp_path / "bad_vitals.csv"     
     csv_file.write_text("patient_id,sbp,dbp\nP01,N/A,80\nP02,120,N/A")
     with pytest.raises(ValueError):
         load_vitals_csv(str(csv_file))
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