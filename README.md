# Day 21 – BeautifulSoup Web Sourcing: Student Attendance Portal

## Objective
Extract structured attendance tables from permitted public HTML pages, validate the records and benchmark a 45,000-record workflow.

## Privacy and data note
Default mode generates 45,000 **synthetic** attendance rows. It does not claim to scrape a real school portal. Student attendance is sensitive personal information. Never scrape private records, bypass logins/CAPTCHAs/access controls, or publish identifiable student data.

## Quick start – Windows CMD
```cmd
py -m venv .venv
.venv\Scripts\activate
python -m pip install -r requirements.txt
copy .env.example .env
python main.py
```
After setup, run the complete workflow with `python main.py`.

## Tests
```cmd
python -m pytest -q
```

## 45,000-record benchmark
The default run generates and validates 45,000 synthetic rows and exports CSV. The actual processing and end-to-end timings are recorded in `outputs/benchmark_report.txt`. Runtime depends on your computer and is not a universal fixed value. This offline benchmark does not measure network scraping time.

## Configure a permitted public table
Edit `.env`:
```text
MODE=scrape
SOURCE_URLS=https://permitted-public-site.example/page1,https://permitted-public-site.example/page2
TABLE_SELECTOR=table#attendance
```
Required headings: Student ID, Student Name, Class, Date and Status (common aliases are supported). Check site terms, robots policy, published rate limits and privacy rules first. Add delays if required by the site. The project intentionally does not automate login or bypass access controls.

## Outputs
- `outputs/student_attendance.csv`
- `outputs/benchmark_report.txt`

## Design notes and trade-offs
BeautifulSoup parses the HTML document structure; Requests handles HTTP with a timeout; Pandas validates and exports bulk records. Offline synthetic benchmarking is repeatable and safe, but it measures generation/validation/export rather than real network extraction. Public portals differ in markup, so the selector and header mapping may need adjustment.

## Security checklist
No hard-coded secrets; `.env` is excluded from Git; only http/https URLs are accepted; embedded URL credentials are rejected; timeout and record/page limits are bounded; required fields, dates, statuses and duplicates are validated; no shell execution or access-control bypass is implemented. Use least-privilege permissions and never commit real student data.

## Limitations
Educational starter only, not a production school information system. Obtain authorization and privacy approval before processing identifiable attendance records.
