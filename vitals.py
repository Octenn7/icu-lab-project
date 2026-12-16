import csv
from dataclasses import dataclass
import json
import os


def get_api_key()->str:
    api_key=os.getenv("HOSPITAL_API_KEY")
    if api_key is None or api_key.strip()=="":
        raise ValueError("HOSPITAL API KEY is missing")
    return api_key.strip()

@dataclass(frozen=True)
class PatientVitals:
     patient_id :str
     sbp : float
     dbp : float

     def __post_init__(self) -> None:
         if self.patient_id is None or self.patient_id == "":
             raise ValueError("Enter a valid value")
         calculate_map(self.sbp, self.dbp)

     def map_score(self) ->float:
         return calculate_map(self.sbp, self.dbp)



def export_quarantine_csv(quarantined_rows:list[dict], filepath:str)->None:
    with open(filepath, mode="w", newline="", encoding="utf-8") as file:
     writer = csv.DictWriter(file, fieldnames=["patient_id" , "sbp", "dbp"], extrasaction="ignore")
     writer.writeheader()
     writer.writerows(quarantined_rows)

def export_shift_report_json(report: dict,filepath:str)->None:
    with open(filepath, mode="w", encoding="utf-8") as file:
     json.dump(report, file, indent=2)


def load_vitals_csv_safe(filepath: str)->tuple[list[dict],list[dict]]:
    valid_records=[]
    quarantined_rows=[]
    with open(filepath, mode="r", newline="", encoding="utf-8") as file:
        reader=csv.DictReader(file)
        for row in reader:  
          try:          
            patient_id=row.get("patient_id")
            sbp=row.get("sbp")
            dbp=row.get("dbp")
            if patient_id is None or sbp is None or dbp is None or patient_id=="" or sbp=="" or dbp=="":
                raise ValueError("Enter a valid number")
            sbp=float(sbp)
            dbp=float(dbp)
            calculate_map(sbp,dbp)
            valid_records.append({"patient_id": patient_id, "sbp":sbp, "dbp":dbp})
          except ValueError:
            quarantined_rows.append(row)
    return valid_records, quarantined_rows



def load_vitals_csv(filepath: str)-> list[dict]:
    record=[]
    with open(filepath, mode="r", newline="", encoding="utf-8") as file:
        reader=csv.DictReader(file)
        for row in reader:
            patient_id=row.get("patient_id")
            sbp=row.get("sbp")
            dbp=row.get("dbp")
            if patient_id is None or sbp is None or dbp is None or patient_id=="" or sbp=="" or dbp=="":
                raise ValueError("Enter valid values for all fields")
            sbp=float(sbp)
            dbp=float(dbp)
            record.append({"patient_id": patient_id, "sbp":sbp, "dbp":dbp})

    return record





def calculate_map(sbp:float, dbp:float)->float:
    if sbp<=0 or dbp<=0 or sbp<dbp:
        raise ValueError("Enter valid values")
    map_val = (sbp+2*dbp)/3
    
    return round(map_val,1)


def calculate_ward_mean_map(records: list[dict])->float:
    total_map=0.0
    if len(records)==0:
        raise ValueError("Enter valid values")
    else:
        for record in records:
            sbp=record.get("sbp")
            dbp=record.get("dbp")
            if sbp is None or dbp is None:
                raise ValueError("Enter a valid value for both SBP and DBP")
            else:
                total_map+=calculate_map(sbp,dbp)
    return round(total_map/len(records),1)



def get_unique_patient_ids(records: list[dict])->set[str]:
    unique_ids=set()
    for record in records:
        patient_id=record.get("patient_id")
        if patient_id is None or patient_id=="":
            raise ValueError("Enter a valid value for patient_id")
        unique_ids.add(patient_id)
    return unique_ids
def find_missing_vitals_patients(admitted_ids: set[str],recorded_ids: set[str])->set[str]:
    return (admitted_ids-recorded_ids)




if __name__ == "__main__":
    sbp=120
    dbp=80
    print(calculate_map(sbp, dbp))

