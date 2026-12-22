from pathlib import Path
import random
import pandas as pd
SEED=2026
ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/"data"/"raw"
def main():
 rng=random.Random(SEED); OUT.mkdir(parents=True,exist_ok=True)
 courses=[("CS101","Programming Fundamentals","Computer Science"),("CS102","Data Structures","Computer Science"),("CS201","Database Systems","Computer Science"),("CS202","Computer Networks","Computer Science"),("CS301","Operating Systems","Computer Science"),("MA101","Engineering Mathematics","Mathematics"),("MA201","Discrete Mathematics","Mathematics"),("EC101","Digital Electronics","Electronics"),("EC201","Signals and Systems","Electronics"),("HS101","Communication Skills","Humanities"),("DS201","Data Analytics","Data Science"),("DS301","Machine Learning Basics","Data Science")]
 pd.DataFrame(courses,columns=["course_code","course_name","department"]).to_csv(OUT/"courses.csv",index=False)
 terms=["2025-T1","2025-T2","2026-T1","2026-T2"]; enrol=[]; results=[]; eid=rid=1
 for ci,(code,_,_) in enumerate(courses):
  for ti,term in enumerate(terms):
   for sn in range(1,11):
    student=f"STU{ci*43+ti*13+sn:04d}"; attempts=2 if sn==10 and (ci+ti)%3==0 else 1
    for attempt in range(1,attempts+1):
     status="WITHDRAWN" if rng.random()<.055 else "ENROLLED"
     date=f"{2025+ti//2}-{1 if ti%2==0 else 7:02d}-{rng.randint(1,25):02d}"
     enrol.append([f"ENR{eid:05d}",student,code,term,attempt,status,date])
     if status=="ENROLLED" and rng.random()>.075:
      score=round(max(0,min(100,rng.gauss(70-ci*2.1+ti*1.1,15))),1)
      results.append([f"RES{rid:05d}",f"ENR{eid:05d}",score,date]); rid+=1
     eid+=1
 enrol.append(enrol[7].copy()); enrol[13][5]=" enrolled "; enrol[29][5]="withdrawn"
 pd.DataFrame(enrol,columns=["enrolment_id","student_id","course_code","term","attempt_no","enrolment_status","enrolment_date"]).to_csv(OUT/"enrolments.csv",index=False)
 pd.DataFrame(results,columns=["result_id","enrolment_id","score","result_date"]).to_csv(OUT/"results.csv",index=False)
 print(f"Generated {len(courses)} courses, {len(enrol)} enrolments and {len(results)} results")
if __name__=="__main__": main()
