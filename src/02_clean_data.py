from pathlib import Path
import pandas as pd
ROOT=Path(__file__).resolve().parents[1]; RAW=ROOT/"data"/"raw"; CLEAN=ROOT/"data"/"clean"
def main():
 CLEAN.mkdir(parents=True,exist_ok=True); log=[]
 def note(issue,rule,n): log.append({"issue":issue,"rule_applied":rule,"rows_affected":int(n)})
 c=pd.read_csv(RAW/"courses.csv",dtype=str); e=pd.read_csv(RAW/"enrolments.csv",dtype=str); r=pd.read_csv(RAW/"results.csv")
 n=len(e); e=e.drop_duplicates("enrolment_id",keep="first"); note("Duplicate enrolment IDs","Keep first row per attempt key.",n-len(e))
 n=len(c); c["course_code"]=c.course_code.str.strip().str.upper(); c=c.drop_duplicates("course_code",keep="first"); note("Duplicate course codes","Trim and uppercase key, then keep first.",n-len(c))
 for col in ["course_name","department"]:
  old=c[col].copy(); c[col]=c[col].str.strip().str.replace(r"\s+"," ",regex=True).str.title(); note("Inconsistent "+col,"Trim, collapse spaces and title-case.",(old!=c[col]).sum())
 e["enrolment_status"]=e.enrolment_status.fillna("").str.strip().str.upper(); bad=~e.enrolment_status.isin(["ENROLLED","WITHDRAWN"])
 note("Non-standard status","Normalise case/spacing; map unknown or blank to ENROLLED.",bad.sum()); e.loc[bad,"enrolment_status"]="ENROLLED"
 e["course_code"]=e.course_code.str.strip().str.upper(); e["term"]=e.term.str.strip().str.upper()
 e["attempt_no"]=pd.to_numeric(e.attempt_no,errors="coerce"); bad=e.attempt_no.isna()|(e.attempt_no<1)
 note("Invalid attempt number","Replace missing or non-positive with 1.",bad.sum()); e.loc[bad,"attempt_no"]=1; e["attempt_no"]=e.attempt_no.astype(int)
 e["enrolment_date"]=pd.to_datetime(e.enrolment_date,errors="coerce"); note("Invalid enrolment date","Retain row with missing date.",e.enrolment_date.isna().sum())
 r["score"]=pd.to_numeric(r.score,errors="coerce"); bad=r.score.notna()&~r.score.between(0,100)
 note("Out-of-range scores","Convert invalid score to missing/pending.",bad.sum()); r.loc[bad,"score"]=pd.NA
 r["result_date"]=pd.to_datetime(r.result_date,errors="coerce")
 n=len(r); r=r.drop_duplicates("result_id",keep="first"); note("Duplicate result IDs","Keep first result key.",n-len(r))
 n=len(r); r=r.drop_duplicates("enrolment_id",keep="first"); note("Multiple results per attempt","Keep first result per attempt.",n-len(r))
 orphan=r[~r.enrolment_id.isin(e.enrolment_id)]; r=r[r.enrolment_id.isin(e.enrolment_id)]
 note("Orphan results","Quarantine unmatched result rows.",len(orphan)); orphan.to_csv(CLEAN/"quarantine_orphan_results.csv",index=False)
 c.to_csv(CLEAN/"courses.csv",index=False); e.to_csv(CLEAN/"enrolments.csv",index=False,date_format="%Y-%m-%d"); r.to_csv(CLEAN/"results.csv",index=False,date_format="%Y-%m-%d")
 pd.DataFrame(log).to_csv(CLEAN/"data_quality_log.csv",index=False); print(pd.DataFrame(log).to_string(index=False))
if __name__=="__main__": main()
