# Usage

Run commands in the source checkout. For the single-file release, use [deployment](deployment.md).

## Inspect a running sandbox

```bash
python harness.py up
python harness.py seed
python harness.py logs
```

Open `http://127.0.0.1:4533`. Sign in as `orbit` using the disposable password in `runtime/dev/secret`. Keep this file private. The second seed reconciles the library and discovers IDs again.

## Command reference

| Make | Direct command | Purpose |
| --- | --- | --- |
| `make up` | `python harness.py up` | Build, generate media, start and provision dev |
| `make seed` | `python harness.py seed` | Reconcile and scan the running project |
| `make test` | `python harness.py test` | Fresh end-to-end scenario and automatic cleanup |
| `make logs` | `python harness.py logs` | Show allowlisted server event keywords |
| `make down` | `python harness.py down` | Stop dev and retain volumes |
| `make reset` | `python harness.py reset` | Delete only this project's volumes and generated state |
| `make verify` | `python harness.py verify` | Run two disposable tests concurrently |

Windows users can substitute `mingw32-make` for `make`. Make delegates to the same Python commands.

## Stop or start over

```bash
python harness.py down
python harness.py up
```

The server reuses the project volumes. To discard them, run `python harness.py reset` instead. Save anything needed from the client directory first. [Testing](testing.md) explains where automated results persist.
