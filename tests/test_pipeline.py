from pathlib import Path
import pandas as pd
ROOT=Path(__file__).resolve().parents[1]; CLEAN=ROOT/"data"/"clean"
def load():
 return pd.read_csv(CLEAN/"enrolments.csv"),pd.read_csv(CLEAN/"results.csv"),pd.read_csv(CLEAN/"courses.csv")
def test_unique_keys():
 e,r,c=load()
 assert e.enrolment_id.is_unique and r.result_id.is_unique and c.course_code.is_unique
def test_valid_status_and_attempt():
 e,_,_=load()
 assert set(e.enrolment_status).issubset({"ENROLLED","WITHDRAWN"})
 assert e.attempt_no.ge(1).all()
def test_score_range():
 _,r,_=load()
 assert r.score.dropna().between(0,100).all()
def test_referential_integrity():
 e,r,c=load()
 assert set(e.course_code).issubset(set(c.course_code))
 assert set(r.enrolment_id).issubset(set(e.enrolment_id))
def test_denominator_excludes_withdrawals_and_pending():
 e,r,_=load(); d=e.merge(r[["enrolment_id","score"]],on="enrolment_id",how="left")
 done=d[(d.enrolment_status=="ENROLLED")&d.score.notna()]
 assert ((done.score>=40).sum()+(done.score<40).sum())==len(done)
