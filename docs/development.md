# Extension development

Start from a passing [source test](testing.md). Keep experimental code on a disposable server.

## Substitute your extension

Run this from the repository root in PowerShell.

```powershell
$env:PLUGIN_ARTIFACT = "../my-plugin/orbit.ndp"
$env:TEST_HOOK = "reference/check.py"
python harness.py test
```

Supply a single .ndp. The harness stops the server and replaces the staged payload. To build first, set PLUGIN_SOURCE to the neighboring checkout and BUILD_HOOK to a trusted shell command run there. PLUGIN_ARTIFACT is relative to this harness and must point to the resulting payload.

`TEST_HOOK` is a self-contained Python file copied into the isolated runner. Read SERVER_URL from the environment, /manifest.json for expected paths and /client/input.json for expected IDs and token (the Subsonic test password). Exit nonzero on a failed assertion. A custom hook owns its checks and replaces the built-in controls. Unset overrides to restore the baseline.

## Build from a neighboring checkout

Set the artifact path above and point the build hook at your own script. For example, if the neighboring project provides `build.py` that writes the requested payload, add these settings in the same PowerShell session.

```powershell
$env:PLUGIN_SOURCE = "../my-plugin"
$env:BUILD_HOOK = "python build.py"
python harness.py test
```

The source launcher stops the server before staging. It clears the designated plugin folder, copies the artifact and starts the server. Package manifest.json and plugin.wasm at the archive root. The CLI assigns the users permission by ID, enables the plugin and restarts Navidrome. The example hook submits a scrobble only. Add a check for your own output.

## Return to the baseline

Open a clean shell without overrides and run `python harness.py test`. Review [CI/CD](ci-cd.md) before opening a pull request.
