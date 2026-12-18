import os,time
from pathlib import Path
from dotenv import load_dotenv
from attendance_scraper.scraper import scrape_pages
from attendance_scraper.benchmark import run_benchmark

ROOT=Path(__file__).resolve().parent
load_dotenv(ROOT/".env")
MODE=os.getenv("MODE","benchmark").strip().lower()
COUNT=int(os.getenv("RECORD_COUNT","45000"))
OUT=ROOT/os.getenv("OUTPUT_DIR","outputs")
TIMEOUT=int(os.getenv("TIMEOUT_SECONDS","20"))
URLS=[u.strip() for u in os.getenv("SOURCE_URLS","").split(",") if u.strip()]
SELECTOR=os.getenv("TABLE_SELECTOR","table#attendance")

def main():
    if MODE not in {"benchmark","scrape"}: raise ValueError("MODE must be benchmark or scrape.")
    if not 1<=COUNT<=200000: raise ValueError("RECORD_COUNT must be between 1 and 200000.")
    if not 1<=TIMEOUT<=120: raise ValueError("TIMEOUT_SECONDS must be between 1 and 120.")
    if not OUT.resolve().is_relative_to(ROOT.resolve()): raise ValueError("OUTPUT_DIR must stay inside project folder.")
    if MODE=="scrape" and not URLS: raise ValueError("Set SOURCE_URLS in .env for scrape mode.")
    started=time.perf_counter()
    if MODE=="benchmark":
        df,processing=run_benchmark(COUNT)
        note="Synthetic benchmark only; not data scraped from a real school portal."
    else:
        df=scrape_pages(URLS,SELECTOR,TIMEOUT)
        processing=time.perf_counter()-started
        note="Fetched from configured public pages; permission and site rules must be checked."
    OUT.mkdir(parents=True,exist_ok=True)
    df.to_csv(OUT/"student_attendance.csv",index=False)
    elapsed=time.perf_counter()-started
    counts=df.status.value_counts().to_dict() if len(df) else {}
    report="\n".join(["DAY 21 - BEAUTIFULSOUP STUDENT ATTENDANCE WEB SOURCING",note,f"Records processed: {len(df):,}",f"Processing/parse time: {processing:.4f} seconds",f"End-to-end runtime: {elapsed:.4f} seconds","Status summary: "+", ".join(f"{k}={v}" for k,v in sorted(counts.items())),"Output: outputs/student_attendance.csv"])
    (OUT/"benchmark_report.txt").write_text(report,encoding="utf-8")
    print(report)

if __name__=="__main__":
    try: main()
    except (ValueError,OSError,RuntimeError) as e: raise SystemExit(f"ERROR: {e}")
