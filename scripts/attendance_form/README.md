# Quick attendance form

This folder contains a minimal web form that records student attendance into an Excel file. It runs with the Python standard library plus `pandas`, which is already part of the project dependencies.

## Usage

```bash
python scripts/attendance_form/server.py --port 8000 --excel-path attendance.xlsx
```

1. Open `http://localhost:8000` in a browser.
2. Enter student details and submit. Each submission appends a row with a timestamp to the Excel file.
3. Stop the server with `Ctrl+C` when finished. The Excel file can be opened directly or uploaded to Google Sheets.

## Using Google Forms instead

If you prefer to pipe data into Google Forms:

1. Create a Google Form with the same fields (name, student ID, course, status, notes).
2. From the form's "Send" menu, copy the POST submission endpoint.
3. Update the form's `action` URL in `server.py` (search for `/submit`) to point at the Google Form endpoint.
4. Comment out `_persist_record` in the `do_POST` method if you only want to store data in Google Sheets.

This keeps the interface lightweight while letting you store attendance either locally (Excel) or in Google Forms/Sheets.
