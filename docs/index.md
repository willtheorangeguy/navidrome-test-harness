# Navidrome Test Harness

Trace a Subsonic scrobble through a Navidrome WebAssembly plugin. Use the packaged check to inspect a working example or run the source suite before changing your own plugin.

## Key features

- Trace a real scrobble to the assigned user and track.
- Generate two tagged MP3 tracks with FFmpeg.
- Replace the native payload and its assertions from a source checkout.
- Run two disposable projects concurrently with `python harness.py verify`.

## Quick start

From a [prepared source checkout](installation.md), run the baseline.

```bash
python harness.py test
```

The runner searches for Dawn and Dusk on Blue Harbor, then submits the first sorted track ID. The plugin writes ORBIT user=orbit track=<id>. Only a new occurrence during the observation window counts.

## Where to next

<div class="wt-grid" markdown>

[:material-rocket-launch: **Getting started**<br>Run the published example](getting-started.md){ .wt-card }

[:material-tune: **Configuration**<br>Choose a port, build or project](configuration.md){ .wt-card }

[:material-code-tags: **Extension development**<br>Substitute your own code](development.md){ .wt-card }

[:material-test-tube: **Testing**<br>Interpret a failed control](testing.md){ .wt-card }

</div>

## Support

Check [troubleshooting](troubleshooting.md) before [opening an issue](https://github.com/willtheorangeguy/navidrome-test-harness/issues). Remove credentials and private URLs from evidence.
