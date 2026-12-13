# Runbook for the background jobs (Pietro, 12 Dec 2026)

Pietro, 12 Dec: use the spare usage on useful work for the channel and its monetization, every 20 minutes, no credit
wasted. Every background job follows this runbook plus its own plan file.

1. Lock: the plan names a LOCK file. If it holds a UTC time under 55 minutes old, stop silently. Otherwise write the
   current UTC time, commit ("<job> lock") and push.
2. Read the plan in full, CLAUDE.md and docs/decisions-log.md (top entries). Load any skills the plan names, if listed.
3. If every backlog item is ticked: disable every scheduled task whose name starts with the job's name (update_trigger,
   ids from list_triggers), clear the lock, push, and stop. A plan may say to keep going with a repeating item instead.
4. Do the FIRST open backlog item end to end. If it is bigger than one run, finish a clean, working part, write what
   remains under the item and leave it unticked.
5. House rules, always: original work only (never copy other creators, courses or sites); every number worked and checked
   by a script kept next to the work; facts only from sources opened in the run, linked; no invented statistics, quotes,
   testimonials, follower counts or credentials; never present Pietro as an investment banker; no em dashes; nothing
   posted, sent, queued, put on sale or contacted; touch only the folders the plan names.
6. Tick the item, add a run log line (time ET, item, what shipped, checks, next), clear the lock, git pull --rebase,
   commit, push (never force-push; many jobs push to this repo). No message to Pietro unless the plan says so or
   something blocks the work (then one PushNotification wrapped in routine_summary tags).
