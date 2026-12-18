import pytest
import pandas as pd
from attendance_scraper.scraper import parse_table,validate_url,validate_data
from attendance_scraper.benchmark import synthetic_attendance

HTML="""<table id="attendance"><thead><tr><th>Student ID</th><th>Student Name</th><th>Class</th><th>Date</th><th>Status</th></tr></thead><tbody><tr><td>S01</td><td>Asha Rao</td><td>10-A</td><td>2026-01-02</td><td>Present</td></tr></tbody></table>"""

def test_parse_table():
    df=parse_table(HTML)
    assert len(df)==1 and df.iloc[0].status=="present"

def test_missing_table():
    with pytest.raises(ValueError,match="No table found"): parse_table("<html>empty</html>")

def test_reject_file_url():
    with pytest.raises(ValueError,match="http/https"): validate_url("file:///etc/passwd")

def test_45k_rows():
    df=synthetic_attendance(45000)
    assert len(df)==45000 and not df.student_id.duplicated().any()

def test_bad_status():
    df=synthetic_attendance(10); df.loc[0,"status"]="unknown"
    with pytest.raises(ValueError,match="Invalid attendance status"): validate_data(df)

def test_invalid_date():
    df=synthetic_attendance(10); df["attendance_date"]=df["attendance_date"].astype("object"); df.loc[0,"attendance_date"]="not-a-date"
    with pytest.raises(ValueError,match="Invalid attendance_date"): validate_data(df)

def test_empty_html():
    with pytest.raises(ValueError,match="HTML content is empty"): parse_table(" ")
