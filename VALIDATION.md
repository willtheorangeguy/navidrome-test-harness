# Local verification

Tested 2026-12-19 on Windows AMD64 with Docker Desktop Linux x86_64 and Compose 5.6.1. The registry advertises Linux amd64 arm64 386 arm/v6 arm/v7 riscv64. Other architectures were not tested.

Server 0.65.0 (b2debbb3). Interface: Go 1.25, Navidrome Go PDK b2debbb31c4c75cfede0c9f757c1abd03de476d4, Extism v1.1.3. See validation.json for the immutable image reference, discovered fixture IDs and result from a clean Git index export.

- Passed the baseline with mingw32-make test, including generation, ffprobe, real setup, repeated seeding, discovery and execution.
- Negative control passed with no fresh marker after disable.
- Two concurrent Compose projects passed and removed their disposable volumes.
- Replacement path passed using a locally built reference artifact and custom hook. No third-party plugin was supplied.
- GitHub-hosted CI has not run.
