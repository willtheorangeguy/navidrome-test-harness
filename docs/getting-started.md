# Getting started

Run the published Navidrome example without building a plugin or mounting your media.

## Prerequisites

Use Linux amd64 containers and Docker Compose with the `wait` command. Check the engine and plugin before downloading the stack.

```bash
docker version
docker compose version
docker compose wait --help
```

## Install

Run this in an empty folder. The download creates a single file named `docker-compose.yml`.

```bash
curl -fL https://github.com/willtheorangeguy/navidrome-test-harness/releases/download/v1.0.0/docker-compose.yml -o docker-compose.yml
```

## First run

1. Start the project. The `init` container generates media and exits successfully before the server starts.

    ```bash
    docker compose up -d
    ```

2. Wait for indexing. The seed service must exit with code zero. Check `docker compose logs seed` if it fails.

    ```bash
    docker compose wait seed
    ```

3. Assign the generated user, restart the server and submit a scrobble. Look for a fresh Orbit log line with a track ID.

    ```bash
    docker compose exec -T server sh /plugins/enable.sh
    docker compose restart server
    docker compose run --rm --no-deps seed
    docker compose run --rm --no-deps check
    docker compose logs server | grep "ORBIT user=orbit track="
    ```

## What just happened

The runner searches for Dawn and Dusk on Blue Harbor, then submits the first sorted track ID. The plugin writes ORBIT user=orbit track=<id>. Only a new occurrence during the observation window counts. IDs can change between runs.

## Next steps

[Inspect or remove the sandbox](deployment.md) or [run the full baseline](testing.md) to see the negative control.
