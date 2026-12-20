# Known Issues — navidrome-test-harness

Concrete defects and gaps found while writing this repository's documentation.
**Nothing here was changed** — each one needs a code, configuration, or
licensing decision rather than a documentation one.

Ordered by severity. See [`docs/roadmap.md`](../roadmap.md) for the narrative version,
which also covers deliberate non-goals.

**1 open:** 1 medium.

## 1. Development checkouts share a Compose project

**Severity:** Medium

**Where:** harness.py

**What:** The default dev project name depends on the server name alone, while credentials live under each checkout.

**Why it matters:** Two clones on one Docker engine can reuse volumes with different credentials. Resetting one can delete the other sandbox.

**Suggested fix:** Consider deriving the interactive project name from a stable checkout identifier and supporting an explicit override.
