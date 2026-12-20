<!-- Logo -->
<h1 align="center">Navidrome Test Harness</h1>

<!-- Tagline -->
<h4 align="center">Trace a Subsonic scrobble through a Navidrome WebAssembly plugin.</h4>

<!-- Badges -->
[![Issues](https://img.shields.io/github/issues/willtheorangeguy/navidrome-test-harness)](https://github.com/willtheorangeguy/navidrome-test-harness/issues)
[![Pull requests](https://img.shields.io/github/issues-pr/willtheorangeguy/navidrome-test-harness)](https://github.com/willtheorangeguy/navidrome-test-harness/pulls)
[![License](https://img.shields.io/github/license/willtheorangeguy/navidrome-test-harness)](LICENSE.md)
[![Release](https://img.shields.io/github/v/release/willtheorangeguy/navidrome-test-harness)](https://github.com/willtheorangeguy/navidrome-test-harness/releases/latest)
[![integration](https://github.com/willtheorangeguy/navidrome-test-harness/actions/workflows/integration.yml/badge.svg)](https://github.com/willtheorangeguy/navidrome-test-harness/actions/workflows/integration.yml)
[![release](https://github.com/willtheorangeguy/navidrome-test-harness/actions/workflows/release.yml/badge.svg)](https://github.com/willtheorangeguy/navidrome-test-harness/actions/workflows/release.yml)
[![docs](https://github.com/willtheorangeguy/navidrome-test-harness/actions/workflows/docs.yml/badge.svg)](https://github.com/willtheorangeguy/navidrome-test-harness/actions/workflows/docs.yml)
[![docs-lint](https://github.com/willtheorangeguy/navidrome-test-harness/actions/workflows/docs-lint.yml/badge.svg)](https://github.com/willtheorangeguy/navidrome-test-harness/actions/workflows/docs-lint.yml)

<!-- Nav -->
[Key features](#key-features) · [Installation](#installation) · [Usage](#usage) · [Documentation](#documentation) · [Support](#support) · [Contributing](#contributing) · [License](#license)

## Key Features

- Trace a real scrobble to the assigned user and track.
- Generate two tagged MP3 tracks with FFmpeg.
- Replace the native payload and its assertions from a source checkout.
- Run two disposable projects concurrently with `python harness.py verify`.

## Installation

In an empty directory with Docker running Linux containers and Compose v2.20 or newer, download the pinned release stack.

```bash
curl -fL https://github.com/willtheorangeguy/navidrome-test-harness/releases/download/v1.0.0/docker-compose.yml -o docker-compose.yml
```

## Usage

```bash
docker compose up -d
docker compose wait seed
docker compose exec -T server sh /plugins/enable.sh
docker compose restart server
docker compose run --rm --no-deps seed
docker compose run --rm --no-deps check
docker compose logs server | grep "ORBIT user=orbit track="
```

The runner searches for Dawn and Dusk on Blue Harbor, then submits the first sorted track ID. The plugin writes ORBIT user=orbit track=<id>. Only a new occurrence during the observation window counts.

Run `docker compose down -v` to delete the sandbox and its test data.

## Documentation

[Documentation site](https://williamvdg.me/navidrome-test-harness/) · [Source guide](docs/index.md) · [Installation](docs/installation.md) · [Usage](docs/usage.md) · [Configuration](docs/configuration.md) · [Troubleshooting](docs/troubleshooting.md)

## Support

File an [issue](https://github.com/willtheorangeguy/navidrome-test-harness/issues/new/choose) with your server version and sanitized failure details.

## Contributing

Contributions welcome. See the org-wide [Contributing Guide](https://github.com/willtheorangeguy/.github/blob/main/CONTRIBUTING.md) and [Code of Conduct](https://github.com/willtheorangeguy/.github/blob/main/CODE_OF_CONDUCT.md).

## License

MIT — see [`LICENSE.md`](LICENSE.md). Upstream software retains its own terms.

## Credits

[Navidrome](https://github.com/navidrome/navidrome/tree/v0.65.0/plugins) supplies the server interface. FFmpeg generates the fixtures. See [upstream.json](upstream.json) for the exact versions.
