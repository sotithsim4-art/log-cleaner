# Automated Log Cleaner

A Python automation tool that scans a folder and deletes files older than a specified number of days. Useful for cleaning up old log files and freeing up disk space.

## What it does
- Scans a folder you specify
- Checks the last modified date of every file
- Deletes files older than your chosen number of days
- Reports exactly what was deleted and what was kept

## How to run

```
python log_cleaner.py
```

## Example output

```
Automated Log Cleaner
---------------------
Enter folder path to clean: C:\Logs
Delete files older than how many days? 30

Scanning 'C:\Logs' for files older than 30 day(s)...
--------------------------------------------------
DELETED: error_log_jan.txt  (last modified: 2026-01-10)
DELETED: access_log_feb.txt (last modified: 2026-02-03)
KEPT:    access_log_jun.txt (last modified: 2026-06-20)
--------------------------------------------------
Done. 2 file(s) deleted, 1 file(s) kept.
```

## Why this matters

Log management is a critical part of cybersecurity operations. Keeping logs clean and organized helps analysts find relevant data faster and prevents storage from filling up.
