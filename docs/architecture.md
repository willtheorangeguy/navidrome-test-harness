# Architecture

## Overview

The launcher generates fixtures before scanning. It resolves live IDs from Navidrome so a clean database can assign new keys on every run.

```mermaid
flowchart LR
    F[FFmpeg] --> V[(Media volume)]
    V -->|read only| S[Navidrome]
    B[Bootstrap] -->|scan| S
    S -->|indexed IDs| C[Client state]
    S --> P[Orbit plugin]
    P -->|log marker| T[Assertion]
    C --> T
```

## Components

### Fixture generator

The pinned FFmpeg 9.0.2-1 image supplies the tools. The generator writes synthetic media and checks it with ffprobe. The manifest names these files.

- `Ada Fern/Blue Harbor/01 - Dawn.mp3`
- `Ada Fern/Blue Harbor/02 - Dusk.mp3`

### Server and bootstrap

The server mounts media read-only. Bootstrap checks readiness, provisions missing state and polls for the fixtures. The Go PDK registers a scrobbler in a WebAssembly module. The server needs both the users permission and an assignment to the test account.

### Reference extension

The runner searches for Dawn and Dusk on Blue Harbor, then submits the first sorted track ID. The plugin writes ORBIT user=orbit track=<id>. Only a new occurrence during the observation window counts.

## Data flow

The source launcher builds before starting the server. Bootstrap writes the expected data and test credential under `/client`. The [reference check](api.md) uses the internal URL `http://server:4533`. Compose resolves server by service name on the internal network. The development UI uses a separate relay bound to loopback.

## Directory layout

```text
bootstrap/      Readiness, setup and discovery
fixtures/       Manifest, generator and image definition
reference/      Plugin sources and build script
release/        Standalone image and Compose template
runtime/        Ignored per-project state
reports/        Local test evidence
```

Compare [configuration](configuration.md) before changing an image or mount.
