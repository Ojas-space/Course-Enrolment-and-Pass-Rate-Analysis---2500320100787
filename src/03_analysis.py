from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
ROOT=Path(__file__).resolve().parents[1]; CLEAN=ROOT/"data"/"clean"; OUT=ROOT/"reports"
def main():
 OUT.mkdir(exist_ok=True); charts=OUT/"charts"; charts.mkdir(exist_ok=True)
 e=pd.read_csv(CLEAN/"enrolments.csv"); r=pd.read_csv(CLEAN/"results.csv"); c=pd.read_csv(CLEAN/"courses.csv")
 d=e.merge(r[["enrolment_id","score"]],on="enrolment_id",how="left").merge(c,on="course_code",how="left")
 d["outcome"]="PENDING"; d.loc[d.enrolment_status.eq("WITHDRAWN"),"outcome"]="WITHDRAWN"
 d.loc[d.enrolment_status.eq("ENROLLED")&d.score.ge(40),"outcome"]="PASS"
 d.loc[d.enrolment_status.eq("ENROLLED")&d.score.lt(40),"outcome"]="FAIL"
 done=d[d.outcome.isin(["PASS","FAIL"])]
 term=d.groupby("term").agg(attempts=("enrolment_id","count"),withdrawals=("outcome",lambda x:(x=="WITHDRAWN").sum()),pending=("outcome",lambda x:(x=="PENDING").sum())).reset_index()
 rates=done.groupby(["course_code","course_name","term"]).agg(passes=("outcome",lambda x:(x=="PASS").sum()),completed=("outcome","size")).reset_index()
 rates["pass_rate_pct"]=(100*rates.passes/rates.completed).round(2)
 overall=done.groupby(["course_code","course_name"]).agg(passes=("outcome",lambda x:(x=="PASS").sum()),completed=("outcome","size")).reset_index()
 overall["pass_rate_pct"]=(100*overall.passes/overall.completed).round(2)
 term.to_csv(OUT/"term_summary.csv",index=False); rates.to_csv(OUT/"course_term_pass_rate.csv",index=False); overall.to_csv(OUT/"course_overall_pass_rate.csv",index=False)
 overall.sort_values(["pass_rate_pct","course_code"],ascending=[False,True]).head(5).to_csv(OUT/"top_5_courses.csv",index=False)
 overall.sort_values(["pass_rate_pct","course_code"]).head(5).to_csv(OUT/"bottom_5_courses.csv",index=False)
 tr=done.groupby("term").agg(passes=("outcome",lambda x:(x=="PASS").sum()),completed=("outcome","size")); tr["rate"]=100*tr.passes/tr.completed
 tr.rate.plot(marker="o",title="Pass Rate Trend by Term",ylabel="Pass rate (%)",xlabel="Term",ylim=(0,100)); plt.tight_layout(); plt.savefig(charts/"term_pass_rate.png"); plt.close()
 overall.sort_values("pass_rate_pct").plot.barh(x="course_code",y="pass_rate_pct",legend=False,title="Pass Rate by Course",xlabel="Pass rate (%)",ylabel="Course"); plt.xlim(0,100); plt.tight_layout(); plt.savefig(charts/"course_pass_rate.png"); plt.close()
 d.outcome.value_counts().reindex(["PASS","FAIL","WITHDRAWN","PENDING"],fill_value=0).plot.bar(title="Outcome Counts",xlabel="Outcome",ylabel="Attempts"); plt.tight_layout(); plt.savefig(charts/"outcome_counts.png"); plt.close()
 d.assign(repeat=d.attempt_no.gt(1)).groupby("course_code").repeat.sum().sort_values().plot.barh(title="Repeat Attempts by Course",xlabel="Repeat attempts",ylabel="Course"); plt.tight_layout(); plt.savefig(charts/"repeat_attempts.png"); plt.close()
 term.set_index("term")[["withdrawals","pending"]].plot(kind="bar",title="Withdrawals and Pending Results",xlabel="Term",ylabel="Attempts"); plt.tight_layout(); plt.savefig(charts/"withdrawals_pending.png"); plt.close()
 print(f"Analysed {len(d)} attempts; {len(done)} completed attempts.")
if __name__=="__main__": main()
