"""Decide whether this timer slot should do the robot's work.

GitHub drops and delays timed runs, so the workflow offers a slot every half hour
and the real work runs only when the last one is old enough. The button and pushes
always run. If GitHub cannot be asked, the robot runs: a spare run is harmless.
"""
import datetime as dt, json, os, urllib.request

GAP = dt.timedelta(hours=5, minutes=30)


def due(event, now, last):
    return event != "schedule" or last is None or now - last >= GAP


def last_work(jobs, now):
    """When the "update" job last ran (or now, if it is running). Skipped and cancelled jobs do not count."""
    times = []
    for j in jobs:
        if j.get("name") != "update":
            continue
        if j.get("status") != "completed":
            times.append(now)
        elif j.get("conclusion") not in ("skipped", "cancelled") and j.get("completed_at"):
            times.append(dt.datetime.fromisoformat(j["completed_at"].replace("Z", "+00:00")))
    return max(times, default=None)


def _get(path):
    req = urllib.request.Request("https://api.github.com/repos/" + os.environ["GITHUB_REPOSITORY"] + path,
                                 headers={"Authorization": "Bearer " + os.environ["GH_TOKEN"],
                                          "Accept": "application/vnd.github+json", "User-Agent": "site-robot"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)


def main():
    event, now = os.environ.get("GITHUB_EVENT_NAME", ""), dt.datetime.now(dt.timezone.utc)
    last = None
    if event == "schedule":
        try:
            since = (now - GAP - dt.timedelta(hours=1)).strftime("%Y-%m-%dT%H:%M:%SZ")
            runs = _get("/actions/workflows/update.yml/runs?per_page=100&created=%3E%3D" + since)["workflow_runs"]
            jobs = []
            for r in runs:
                if str(r["id"]) != os.environ.get("GITHUB_RUN_ID"):
                    jobs += _get(f"/actions/runs/{r['id']}/jobs")["jobs"]
            last = last_work(jobs, now)
        except Exception as e:
            print(f"Could not read earlier runs ({type(e).__name__}: {e}). Running anyway.")
    run = due(event, now, last)
    print(f"event={event} last_work={last} run={run}")
    out = os.environ.get("GITHUB_OUTPUT")
    if out:
        with open(out, "a") as f:
            f.write(f"run={'true' if run else 'false'}\n")


if __name__ == "__main__":
    main()
