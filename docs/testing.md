# Testing

Run the source suite from a clean shell to exercise setup, extension behavior and cleanup in one command.

```bash
python harness.py test
```

## What must pass

1. Build the fixture tools and start Navidrome with fresh volumes.
2. Discover the expected media twice. The second seed must return the same data.
3. Submit a real scrobble and detect a fresh marker for the assigned user and track.
4. Disable the plugin, restart and submit again. The marker count must stay unchanged for the 20-second observation window.

## Evidence

The launcher writes `reports/<suffix>/result.json` and `events.log` before cleanup. Look for `"passed": true` and a negative control of `no fresh marker after disable`. The repository's `validation.json` is a recorded example from Navidrome 0.65.0 (b2debbb3).

## Concurrency

```bash
python harness.py verify
```

This starts two separate test projects. Each gets its own media, credentials and state. Both must exit successfully. A replacement hook owns its assertions and skips the default control. See [troubleshooting](troubleshooting.md) to keep a failed run.
