import pytest
import sqlite3
import db

def test_get_ward_vitals(tmp_path):
     db_path=str(tmp_path/"test_icu.db")
     db.init_db(db_path)
     db.add_patient(db_path,"P01","ICU-A","2023-01-01 10:00:00")
     db.add_patient(db_path,"P02","ICU-B","2023-01-02 10:30:00")
     db.add_patient(db_path,"P03","ICU-A","2023-01-02 10:25:00")
     db.add_vitals_reading(db_path,"P01",125,88,"2023-01-01 23:05:00")
     db.add_vitals_reading(db_path,"P01",120,80,"2023-01-01 10:01:00")
     db.add_vitals_reading(db_path,"P02",123,79,"2023-01-02 11:55:00")
     result_a= db.get_ward_vitals(db_path,"ICU-A")
     result_b=db.get_ward_vitals(db_path,"ICU-Z")
     assert result_a==[("P01","ICU-A",120,80,"2023-01-01 10:01:00"),("P01","ICU-A",125,88,"2023-01-01 23:05:00")]
     assert result_b==[]

def test_get_patients_without_vitals(tmp_path):
     db_path=str(tmp_path/"test_icu.db")
     db.init_db(db_path)
     db.add_patient(db_path,"P01","ICU-A","2023-01-01 10:00")
     db.add_patient(db_path,"P02","ICU-B","2023-01-02 10:10")
     db.add_patient(db_path,"P03","ICU-A","2023-01-02 10:05")
     db.add_vitals_reading(db_path,"P01",120,80,"2023-01-01 10:30")
     result=db.get_patients_without_vitals(db_path)
     assert result==[("P03","ICU-A","2023-01-02 10:05"),("P02","ICU-B","2023-01-02 10:10")]


def test_add_and_get_patient_vitals(tmp_path):
    db_path= str(tmp_path/"test_icu.db")
    db.init_db(db_path)
    db.add_patient(db_path,"P01", "Ward A", "2023-01-01 10:00:00")
    db.add_patient(db_path,"P02", "Ward B", "2023-01-01 11:00:00")
    db.add_vitals_reading(db_path,"P01", 120, 80, "2023-01-02 10:30:00")
    db.add_vitals_reading(db_path,"P01", 130, 85, "2023-01-01 10:15:00")
    db.add_vitals_reading(db_path,"P02", 110, 70, "2023-01-01 11:00:00")
    result=db.get_patient_vitals(db_path,"P01")
    assert result==[(130, 85, "2023-01-01 10:15:00"), (120, 80, "2023-01-02 10:30:00")]
    assert db.get_patient_vitals(db_path,"P99999")==[]


def test_ghost_patient_rejected(tmp_path):
        db_path=str(tmp_path/"test_icu.db")
        db.init_db(db_path)
        with pytest.raises(sqlite3.IntegrityError):
            db.add_vitals_reading(db_path,"P99999", 120, 80, "2023-01-01 10:30:00")