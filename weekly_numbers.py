"""Weekly numbers for the Sunday email (Pietro, 30 Dec 2026): followers and views, last full week against the one before.

  python weekly_numbers.py        read Instagram, write docs/weekly/numbers.json

Runs in GitHub Actions (weekly-numbers.yml), where the token lives. The "Weekly numbers email" scheduled task starts it,
reads the file and writes the email. It only reads from Instagram and never posts. A figure Meta does not give is null
with a reason in "problems": never estimated. Sales never go in this file: the repo may be public.

A week is Sunday to Saturday, Eastern time. The same file works in any channel's repo with IG_ACCESS_TOKEN (and
IG_USER_ID when the token reaches more than one account)."""
import json
import os
import sys
import urllib.error
import urllib.parse
import urllib.request
from datetime import date, datetime, time, timedelta, timezone
from pathlib import Path
from zoneinfo import ZoneInfo

EASTERN = ZoneInfo("America/New_York")
ROOT = f"https://graph.facebook.com/{os.environ.get('GRAPH_VERSION') or 'v21.0'}"
HERE = Path(__file__).resolve().parent
OUT = HERE / "docs" / "weekly" / "numbers.json"
DAILY = HERE / "docs" / "daily" / "performance.json"      # follower counts publish.py already keeps, where it exists


def get(path, **params):
    token = os.environ["IG_ACCESS_TOKEN"]
    url = f"{ROOT}/{path}?" + urllib.parse.urlencode({**params, "access_token": token})
    try:
        with urllib.request.urlopen(url, timeout=60) as response:
            return json.loads(response.read())
    except urllib.error.HTTPError as error:
        body = error.read().decode(errors="replace").replace(token, "<token>")
        raise RuntimeError(f"Graph API {error.code} on {path}: {body[:300]}") from None


def account_id():
    explicit = os.environ.get("IG_USER_ID", "").strip()
    if explicit:
        return explicit
    pages = get("me/accounts", fields="instagram_business_account{id}").get("data", [])
    ids = [p["instagram_business_account"]["id"] for p in pages if p.get("instagram_business_account")]
    if len(ids) != 1:
        raise RuntimeError(f"{len(ids)} Instagram accounts reachable with this token; set IG_USER_ID")
    return ids[0]


def last_full_week(today):
    """The Sunday that starts the last finished Sunday-to-Saturday week."""
    this_sunday = today - timedelta(days=(today.weekday() + 1) % 7)
    return this_sunday - timedelta(days=7)


def total(ig, metric, start, problems, **extra):
    """One figure for the seven days from `start`."""
    since = int(datetime.combine(start, time(0), EASTERN).timestamp())
    until = int(datetime.combine(start + timedelta(days=7), time(0), EASTERN).timestamp())
    try:
        data = get(f"{ig}/insights", metric=metric, period="day", metric_type="total_value",
                   since=since, until=until, **extra).get("data", [])
        return data[0]["total_value"] if data else None
    except Exception as error:
        problems.append(f"{metric}, week of {start}: {error}")
        return None


def value(total_value):
    return (total_value or {}).get("value")


def follows(total_value):
    """(new follows, unfollows) from the follow_type breakdown."""
    rows = ((total_value or {}).get("breakdowns") or [{}])[0].get("results") or []
    by = {r["dimension_values"][0]: r["value"] for r in rows}
    return by.get("FOLLOWER"), by.get("NON_FOLLOWER")


def nearest(history, day, slack=2):
    """The count on `day`, or on the closest earlier day within `slack` days, as (date, count)."""
    for back in range(slack + 1):
        d = (day - timedelta(days=back)).isoformat()
        if d in history:
            return d, history[d]
    return None, None


def load(path, key):
    try:
        return json.loads(path.read_text()).get(key) or {}
    except (OSError, ValueError):
        return {}


def build(ig, now):
    problems = []
    today = now.astimezone(EASTERN).date()
    week = last_full_week(today)
    history = {**load(DAILY, "followers_by_day_et"), **load(OUT, "followers_by_day_et")}
    profile = get(ig, fields="username,followers_count,media_count")
    history[today.isoformat()] = profile["followers_count"]
    weeks = {}
    for name, start in (("last_week", week), ("week_before", week - timedelta(days=7))):
        new, lost = follows(total(ig, "follows_and_unfollows", start, problems, breakdown="follow_type"))
        weeks[name] = dict(start=start.isoformat(), end=(start + timedelta(days=6)).isoformat(),
                           views=value(total(ig, "views", start, problems)), reach=value(total(ig, "reach", start, problems)),
                           new_follows=new, unfollows=lost)
    then_day, then = nearest(history, today - timedelta(days=7))
    if then is None:
        problems.append("followers a week ago: no count was recorded then")
    return dict(updated_utc=now.isoformat(timespec="seconds"), account=profile.get("username"),
                followers_now=profile["followers_count"], followers_a_week_ago=then, followers_a_week_ago_date=then_day,
                followers_change=None if then is None else profile["followers_count"] - then,
                **weeks, followers_by_day_et=dict(sorted(history.items())[-120:]), problems=problems)


def main():
    out = build(account_id(), datetime.now(timezone.utc))
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(out, indent=1) + "\n")
    print(json.dumps({k: v for k, v in out.items() if k != "followers_by_day_et"}, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main())
