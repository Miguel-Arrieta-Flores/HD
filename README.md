# Academic Performance Dashboard

This workspace contains a simple Flask application that serves an academic performance
dashboard based on a CSV file (`archivo.csv`).  All of the program logic is handled
in `import_csv.py` (previously `import csv.py`).

## Features

- Filter data by **carrera** and **año**.
- Import a new CSV file using the dashboard UI (replaces `archivo.csv`).
- Export the currently filtered dataset to CSV.
- Toggle visibility of "Casos de riesgo" (students with grade < 6.0).
- Backend metrics (average grade, fail rate, etc.) are computed in Python.

## Running

1. Make sure you have a Python environment with the requirements installed:
   ```bash
   pip install -r requirements.txt
   # or: pip install flask pandas
   ```
2. Start the server:
   ```bash
   python app.py
   ```
3. Open `http://localhost:5000` in your browser.

## Notes

- The template `templates/dashboard.html` contains the front‑end layout; styling and
  collapse/expand behavior is handled by a small JavaScript snippet but all data is
  injected from Python.
- The CSV path is relative to the project root, so you can replace `archivo.csv`
  via the import button or by editing the file directly.
