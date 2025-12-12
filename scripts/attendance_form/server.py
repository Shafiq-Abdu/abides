"""Minimal attendance form web server.

This script serves a simple HTML form that collects attendance entries and
saves them to an Excel file. It is intentionally lightweight so it can run in
restricted environments without additional web frameworks.
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
import os
from http.server import BaseHTTPRequestHandler, HTTPServer
from typing import Dict, List
from urllib.parse import parse_qs

import pandas as pd


FORM_TEMPLATE = """
<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1" />
  <title>Student Attendance</title>
  <style>
    body { font-family: Arial, sans-serif; margin: 2rem; }
    form { max-width: 480px; }
    label { display: block; margin-top: 0.75rem; font-weight: bold; }
    input, select { width: 100%; padding: 0.5rem; margin-top: 0.25rem; }
    .inline { display: flex; gap: 1rem; align-items: center; }
    .inline label { font-weight: normal; margin-top: 0; }
    button { margin-top: 1rem; padding: 0.6rem 1rem; font-size: 1rem; }
    .note { margin-top: 1rem; color: #555; font-size: 0.9rem; }
  </style>
</head>
<body>
  <h1>Student Attendance</h1>
  <form method="POST" action="/submit">
    <label for="student_name">Student name</label>
    <input id="student_name" name="student_name" required />

    <label for="student_id">Student ID</label>
    <input id="student_id" name="student_id" />

    <label for="course">Course / Class</label>
    <input id="course" name="course" />

    <label for="status">Status</label>
    <div class="inline">
      <label><input type="radio" name="status" value="Present" checked /> Present</label>
      <label><input type="radio" name="status" value="Absent" /> Absent</label>
      <label><input type="radio" name="status" value="Late" /> Late</label>
    </div>

    <label for="notes">Notes</label>
    <input id="notes" name="notes" placeholder="Optional" />

    <button type="submit">Submit</button>
  </form>
  <p class="note">Entries are saved to <code>{excel_path}</code>. Keep this tab open while collecting attendance.</p>
</body>
</html>
"""


class AttendanceHandler(BaseHTTPRequestHandler):
    """Request handler serving the attendance form and capturing submissions."""

    excel_path: str = "attendance.xlsx"

    def _set_headers(self, status: int = 200, content_type: str = "text/html") -> None:
        self.send_response(status)
        self.send_header("Content-type", content_type)
        self.end_headers()

    def do_GET(self) -> None:  # noqa: N802 - BaseHTTPRequestHandler interface
        if self.path == "/" or self.path == "/index.html":
            self._set_headers()
            html = FORM_TEMPLATE.format(excel_path=self.excel_path)
            self.wfile.write(html.encode("utf-8"))
        elif self.path == "/health":
            self._set_headers(content_type="application/json")
            self.wfile.write(json.dumps({"status": "ok"}).encode("utf-8"))
        else:
            self.send_error(404, "Not Found")

    def do_POST(self) -> None:  # noqa: N802 - BaseHTTPRequestHandler interface
        if self.path != "/submit":
            self.send_error(404, "Not Found")
            return

        content_length = int(self.headers.get("Content-Length", 0))
        raw_body = self.rfile.read(content_length).decode("utf-8")
        values = parse_qs(raw_body)

        record = {
            "timestamp": dt.datetime.utcnow().isoformat(),
            "student_name": self._first(values, "student_name"),
            "student_id": self._first(values, "student_id"),
            "course": self._first(values, "course"),
            "status": self._first(values, "status", default="Present"),
            "notes": self._first(values, "notes"),
        }

        self._persist_record(record)

        self._set_headers()
        response = "<p>Saved. <a href=\"/\">Back to form</a></p>"
        self.wfile.write(response.encode("utf-8"))

    @staticmethod
    def _first(values: Dict[str, List[str]], key: str, default: str | None = None) -> str:
        return values.get(key, [default])[0] or ""

    def _persist_record(self, record: Dict[str, str]) -> None:
        if os.path.exists(self.excel_path):
            existing = pd.read_excel(self.excel_path)
            df = pd.concat([existing, pd.DataFrame([record])], ignore_index=True)
        else:
            df = pd.DataFrame([record])
        df.to_excel(self.excel_path, index=False)


def run_server(port: int, excel_path: str) -> None:
    AttendanceHandler.excel_path = excel_path
    with HTTPServer(("0.0.0.0", port), AttendanceHandler) as httpd:
        print(f"Serving attendance form on http://localhost:{port} -> {excel_path}")
        httpd.serve_forever()


def main() -> None:
    parser = argparse.ArgumentParser(description="Serve a minimal attendance form")
    parser.add_argument("--port", type=int, default=8000, help="Port to listen on (default: 8000)")
    parser.add_argument(
        "--excel-path",
        type=str,
        default="attendance.xlsx",
        help="Path to the Excel file where submissions are stored",
    )
    args = parser.parse_args()
    run_server(args.port, args.excel_path)


if __name__ == "__main__":
    main()
