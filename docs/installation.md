# Installation

Choose the released stack to run a packaged example. Choose source to supply a new extension or run a negative control.

## Requirements

The tested host uses Windows AMD64 and Docker Desktop with Linux x86_64 containers. Linux CI runs on Ubuntu. Verify `docker compose wait --help` and `docker info` before setup. Image pulls require network access.

## Install the harness

=== "Release"

    Download [docker-compose.yml](https://github.com/willtheorangeguy/navidrome-test-harness/releases/tag/v1.0.0) from the release assets. Follow [Getting started](getting-started.md). The images are public and setup generates credentials locally.

=== "Source"

    Use Git, Python 3.12 and Docker Compose. Use Go 1.25.5 and check it with `go version`. The builder checks out the pinned PDK.

    ```bash
    git clone https://github.com/willtheorangeguy/navidrome-test-harness.git
    cd navidrome-test-harness
    python --version
    python harness.py test
    ```

## Verify the installation

A source test exits zero with `"passed": true` in the newest `reports/<suffix>/result.json`. For a release, check the [expected result](api.md) after the seed service exits.

## Upgrading

Use [Releases](https://github.com/willtheorangeguy/navidrome-test-harness/releases) to select a new pair of image digests. Preserve any reports you want to compare. Reset disposable data with the old configuration before switching server versions.

## Uninstalling

Run `docker compose down -v` from the release directory or `python harness.py reset` from the development checkout. Delete the downloaded file or checkout after saving any reports. Neither command purges Docker's shared image cache.
