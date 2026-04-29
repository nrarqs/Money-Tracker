Money Tracker CLI
A simple Python tool to track your daily expenses and export them to PDF. Works on Windows, macOS, and Linux.

Features
Add & Delete: Quickly log expenses or remove mistakes.

SQL Storage: All data is saved in a local expenses.db file.

PDF Export: Generate a clean report of today's spending.

Auto-Open: The PDF opens automatically after generation.

1.pip install fpdf2

2.python MoneyTrackerV1.py

Requirements
Python 3.x

fpdf2 library

File Structure
MoneyTrackerV1.py: The main script.

expenses.db: Created automatically on the first run.

Report_YYYY-MM-DD.pdf: Generated when you choose the export option.

Contact
nrarress@gmail.com
