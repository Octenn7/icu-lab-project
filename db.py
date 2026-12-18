import sqlite3
def init_db(db_path:str)->None:     
    with sqlite3.connect(db_path) as conn:
        conn.execute("PRAGMA foreign_keys = ON;")
        conn.execute("""CREATE TABLE IF NOT EXISTS patients
        (patient_id TEXT PRIMARY KEY NOT NULL, ward TEXT NOT NULL, admitted_at TEXT NOT NULL)""")
        conn.execute("""CREATE TABLE IF NOT EXISTS vitals_readings (
        reading_id INTEGER PRIMARY KEY AUTOINCREMENT,patient_id TEXT NOT NULL,sbp REAL NOT NULL,dbp REAL NOT NULL,recorded_at TEXT NOT NULL, FOREIGN KEY (patient_id) REFERENCES patients(patient_id))""")
def add_patient(db_path:str, patient_id:str, ward:str, admitted_at:str)-> None:
    with sqlite3.connect(db_path) as conn:
        conn.execute("PRAGMA foreign_keys=ON;")
        conn.execute("INSERT INTO patients (patient_id,ward,admitted_at) VALUES(?,?,?)", (patient_id, ward, admitted_at))

def add_vitals_reading(db_path:str, patient_id:str, sbp:float, dbp:float, recorded_at:str)->None:
    with sqlite3.connect(db_path) as conn:
        conn.execute("PRAGMA foreign_keys=ON;")
        conn.execute("INSERT INTO vitals_readings(patient_id,sbp,dbp,recorded_at) VALUES(?,?,?,?)",(patient_id,sbp,dbp,recorded_at))