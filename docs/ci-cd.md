# CI/CD

The integration workflow runs `make test` on Ubuntu for pushes, pull requests and manual runs. It uploads local reports as the evidence artifact even on failure. Inspect [workflow runs](https://github.com/willtheorangeguy/navidrome-test-harness/actions) for the exact commit.

## Validate packaging

```bash
python release.py test navidrome-test-harness:local
```

This creates a local Linux image and `dist/docker-compose.yml`, runs the packaged scenario and removes the temporary project. Use the [source tests](testing.md) to exercise the full negative control.

## Release a version

A stable tag matching `vMAJOR.MINOR.PATCH` triggers the release workflow. It tests the image before authenticating to GHCR. It pushes the tagged package, reads the registry digest and attaches `docker-compose.yml` to the GitHub release. The file references a separate official server image. Credentials are generated during setup.

## Documentation checks

The Docs Lint workflow runs Markdown style, a strict build and external links on documentation pull requests. The Docs workflow deploys merged site changes to Pages. The shared template supplies Material, design assets and the inherited configuration.

From a fresh checkout, fetch the shared template in PowerShell.

```powershell
git clone --depth 1 https://github.com/willtheorangeguy/mkdocs .mkdocs-shared
```

Follow the [shared rollout instructions](https://github.com/willtheorangeguy/mkdocs/blob/main/ROLLOUT.md) to install dependencies and stage design assets. Run `mkdocs build --strict` before submitting changes.
