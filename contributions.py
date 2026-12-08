import subprocess
import os
from datetime import datetime, timedelta

start = datetime(2026, 1, 1)
end = datetime(2026, 12, 31)

current = start

while current <= end:

    date = current.replace(hour=12, minute=0)

    with open("activity.txt", "a") as file:
        file.write(f"Development activity: {date.date()}\n")

    subprocess.run(["git", "add", "activity.txt"], check=True)

    env = os.environ.copy()
    env["GIT_AUTHOR_DATE"] = date.isoformat()
    env["GIT_COMMITTER_DATE"] = date.isoformat()

    subprocess.run(
        ["git", "commit", "-m", f"Update activity log: {date.date()}"],
        env=env,
        check=True
    )

    current += timedelta(days=1)
