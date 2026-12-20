# Configuration

The baseline needs no environment file. Use shell variables for source overrides and keep credentials out of version control.

## Precedence

The Python launcher reads its process environment. Compose interpolates shell values ahead of its local `.env` defaults. Python-only settings such as `TEST_HOOK` must be exported. An explicit artifact skips the reference build.

## Options

| Variable | Default | Effect |
| --- | --- | --- |
| `UI_PORT` | `4533` | Change the development or release UI port on loopback. |
| `SERVER_IMAGE` | Pinned Navidrome image | Replace the entire reference for a compatibility run. |
| `HARNESS_PROJECT` | `dev` or a random test suffix | Select a project using lowercase letters and digits. Reserve `dev` for interactive use and avoid `build`. |
| `KEEP_ON_FAILURE` | Unset | Set to `1` to keep a failed source test. |
| `TEST_HOOK` | Built-in assertions | Path to a self-contained Python file copied to the runner. |
| `PLUGIN_ARTIFACT` | Reference build | Path to one .ndp archive. |
| `PLUGIN_SOURCE` | Unset | Working directory for the optional build command. |
| `BUILD_HOOK` | Unset | Trusted local shell command to build before staging the artifact. |

## Examples

Start a sandbox on an alternate port in PowerShell.

```powershell
$env:UI_PORT = "18090"
python harness.py up
python harness.py down
Remove-Item Env:UI_PORT
```

For a controlled version check, start from this known pin and change the entire value to the candidate tag and digest.

```bash
SERVER_IMAGE='navidrome/navidrome:0.65.0@sha256:9e53a54af883627d7c4ca54a7a11c804e4b89844544eb715656fa93badce0ce4' python harness.py test
```

See [extension development](development.md) for artifact and test settings and [troubleshooting](troubleshooting.md) for failed projects.

## Credentials

The local orbit user is a disposable administrator and the assigned listener. The runner uses the generated password to call Subsonic. Never use production credentials. Do not upload `runtime/` or unsanitized server logs.
