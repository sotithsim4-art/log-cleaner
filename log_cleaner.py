import os
import datetime

def clean_logs(folder, days_old):
    if not os.path.isdir(folder):
        print(f"Error: Folder '{folder}' not found.")
        return

    now = datetime.datetime.now()
    cutoff = now - datetime.timedelta(days=days_old)
    deleted = []
    skipped = []

    print(f"\nScanning '{folder}' for files older than {days_old} day(s)...")
    print("-" * 50)

    for filename in os.listdir(folder):
        filepath = os.path.join(folder, filename)
        if not os.path.isfile(filepath):
            continue

        modified = datetime.datetime.fromtimestamp(os.path.getmtime(filepath))

        if modified < cutoff:
            try:
                os.remove(filepath)
                deleted.append(filename)
                print(f"DELETED: {filename}  (last modified: {modified.strftime('%Y-%m-%d')})")
            except Exception as e:
                print(f"ERROR deleting {filename}: {e}")
        else:
            skipped.append(filename)
            print(f"KEPT:    {filename}  (last modified: {modified.strftime('%Y-%m-%d')})")

    print("-" * 50)
    print(f"Done. {len(deleted)} file(s) deleted, {len(skipped)} file(s) kept.")

print("Automated Log Cleaner")
print("---------------------")
folder = input("Enter folder path to clean: ").strip()
days = input("Delete files older than how many days? ").strip()

if not days.isdigit():
    print("Please enter a valid number of days.")
else:
    clean_logs(folder, int(days))
