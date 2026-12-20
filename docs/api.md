# API

Use the authenticated Subsonic API to submit a real event to the scrobbler. Run the [packaged check](getting-started.md) to exercise the interface.

## Server requests

The internal base URL is `http://server:4533`. Subsonic requests use the generated user and password, client orbit, version 1.16.1 and JSON format. Keep complete request URLs private.

| Operation | Example from the baseline |
| --- | --- |
| `POST /auth/createAdmin` | Create orbit on a fresh volume. |
| `GET /rest/ping` | Read the authenticated server version. |
| `GET /rest/startScan` | Request a scan. |
| `GET /rest/search3` | Use an empty query and verify both tracks share the album. |
| `GET /rest/scrobble` | Send the discovered id with submission=true. |

## Expected result

The runner searches for Dawn and Dusk on Blue Harbor, then submits the first sorted track ID. The plugin writes ORBIT user=orbit track=<id>. Only a new occurrence during the observation window counts. This example uses the IDs from the checked-in validation record.

```text
ORBIT user=orbit track=2uIUkjQiFtI6FpLGW2glOC
```

Use the current [runner input](development.md) when writing an assertion. A successful HTTP response alone does not establish that the reference extension ran.
