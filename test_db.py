import pytest
import sqlite3
import db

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