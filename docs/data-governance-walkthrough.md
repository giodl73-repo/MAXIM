# Data governance walkthrough

**Reader question:** How can a team keep a useful aggregate report while
limiting access to the individual records that produce it?

This is a fictional engineering example for an internal learning platform.
It assumes the team has already approved the reporting purpose and set
retention policies. The durations illustrate how to implement a policy.
For the surrounding concepts, see [privacy and data law](../law/03-PRIVACY-DATA.md),
[secure design](../security-engineering/02-SECURE-DESIGN.md), and
[cloud data platforms](../cloud-architecture/07-DATA-PLATFORMS.md).

## Map what the report uses

The platform needs weekly course-completion counts. The analytics service
accepts a course identifier, a completion timestamp, and a scoped learner
identifier for deduplication. It drops free text and email at ingestion.
The team records the purpose, processing actions, and owner for each copy.
This inventory follows the approach in the NIST Privacy Framework.
[@nistPrivacyFramework10, Table 2]

| Copy | Who can access it | Example lifecycle |
| --- | --- | --- |
| Raw completion events | Ingestion job and designated operators | Expire after 30 days. |
| Deduplicated learner records | Transformation service and approved support staff | Expire after 90 days. Remove eligible records through the deletion workflow. |
| Weekly totals by course | Reporting users | Review every quarter. Suppress small groups under the reporting policy and rebuild open reporting windows after eligible deletions. |
| Backup snapshots | Recovery operators | Expire under the backup schedule. Replay pending deletions before serving any restored snapshot. |

Enforce those access rules at storage and serving boundaries. A dashboard
consumer gets permission to read weekly totals. The transformation service
has a separate identity with narrower write rights. The role that can
authorize an exception is recorded alongside the dataset owner.

## Trace a number back to its inputs

Each published report records the input snapshot identifiers, transformation
version, run ID, responsible service, and output version. The snapshot and
the report are **entities**, the transformation is an **activity**, and the
responsible service is an **agent** in the W3C PROV vocabulary. Keep those
links in the catalog. Keep learner identifiers out of provenance events.
[@w3cProvOverview, §1]

For example, a weekly total of 240 came from snapshot `events-week-12-v3`
using transform `completions-v8` in run `run-104`. A correction produces
a new report version with the replacement snapshot and run recorded. The
dashboard points to the current output. An authorized operator can tell
which inputs produced either version without searching application logs
for personal identifiers.

## Exercise deletion and recovery

1. Create a synthetic learner who completes one course twice and another
   course once. Verify that the report counts one completion for each
   course after deduplication, subject to the small-group rule.
2. Submit an eligible deletion. Have the workflow locate the learner's
   records, remove them from active stores, and recompute affected reports
   that are still in their correction window. Record the outcome and any
   copies with a separate expiry schedule.
3. Restore a snapshot taken before the deletion in a restricted environment.
   Replay eligible deletions recorded after the snapshot, including requests
   that already completed on the original system. Rebuild dependent outputs
   and verify that the learner's records stay absent before serving them.
4. Repeat the deletion request. The corrected counts should remain stable,
   and the status should identify the earlier completed request.

### Decide whether to reopen the dashboard

A restored snapshot contains two raw events for the same learner and course,
one deduplicated completion, and a weekly total of 241. A deletion for that
learner completed after the snapshot was taken. The week is still in its
correction window, and the corrected count is above the reporting threshold.
The dashboard cache still holds 241.

What must change before the team can reopen the dashboard? What would you
check if the learner is absent from the restored tables but the dashboard
still shows 241?

**Check your answer.** Keep the restored environment restricted. Replay the
deletion against the eligible raw events and remove or rebuild the
deduplicated row. Recompute the weekly report from the corrected inputs,
so the count falls by one to 240. Publish that report version and invalidate
or refresh the old dashboard cache. Verify that neither active table
contains the learner and that the dashboard serves the new report.

If the tables are clean but the dashboard still shows 241, inspect the
report version and its input lineage, then check the dashboard cache.
Replay the same deletion once more to verify that it leaves the count at
240. The original backup remains restricted under its own expiry schedule.

### Reproduce the counting check

Run this Python example with an already selected reporting week. The
synthetic events contain one row per other learner and two rows for the
learner whose deletion must be replayed.

```python
def weekly_count(events, course):
    return len({learner for event_course, learner in events if event_course == course})


def replay_deletions(events, deleted_learners):
    return [event for event in events if event[1] not in deleted_learners]


course = "course-a"
snapshot = [(course, f"learner-{i}") for i in range(240)]
snapshot.extend([(course, "removed-learner")] * 2)
assert len(snapshot) == 242
assert weekly_count(snapshot, course) == 241

deleted_since_snapshot = {"removed-learner"}
corrected = replay_deletions(snapshot, deleted_since_snapshot)
assert all(learner not in deleted_since_snapshot for _, learner in corrected)
assert weekly_count(corrected, course) == 240
assert replay_deletions(corrected, deleted_since_snapshot) == corrected
```

The example checks the count and repeat replay in memory. Before reopening
the real dashboard, separately verify the rebuilt report version and the
response served after cache refresh.
