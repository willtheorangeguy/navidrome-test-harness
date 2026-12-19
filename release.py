"""Build and test the standalone distribution before publishing it."""

from pathlib import Path
import os
import re
import subprocess
import sys
import uuid

ROOT = Path(__file__).resolve().parent
os.chdir(ROOT)
KIND = "navidrome"
mode, image = sys.argv[1:]
if not re.fullmatch(r"[a-z0-9./_-]+(?:@sha256:[a-f0-9]{64}|:[A-Za-z0-9._-]+)", image):
    raise SystemExit("Expected an image tag or digest")
dist = Path("dist")
dist.mkdir(exist_ok=True)
compose = dist / "docker-compose.yml"
compose.write_text(
    Path("release/compose.yml").read_text().replace("HARNESS_IMAGE", image)
)
if mode == "render":
    sys.exit()
if mode != "test":
    raise SystemExit("Usage: python release.py test|render IMAGE")


def run(*args):
    subprocess.run(args, check=True, timeout=720)


if KIND in {"emby", "jellyfin", "navidrome"}:
    os.environ["RUN"] = "release"
    run(sys.executable, "reference/build.py")
source = os.environ.get("GITHUB_REPOSITORY", "")
labels = (
    ["--label", "org.opencontainers.image.source=https://github.com/" + source]
    if source
    else []
)
run("docker", "build", *labels, "-f", "release/Dockerfile", "-t", image, ".")
cmd = [
    "docker",
    "compose",
    "-f",
    str(compose),
    "-p",
    KIND + "release" + uuid.uuid4().hex[:10],
]


def dc(*args):
    run(*cmd, *args)


os.environ["UI_PORT"] = "0"
dc("config", "-q")
try:
    dc("up", "-d")
    dc("wait", "seed")
    dc("exec", "-T", "server", "sh", "/plugins/enable.sh")
    dc("restart", "server")
    dc("run", "--rm", "--no-deps", "seed")
    import time

    for attempt in range(30):
        logs = subprocess.check_output(cmd + ["logs", "server"])
        if b"Loaded plugin" in logs and b"plugin=orbit" in logs:
            break
        time.sleep(1)
    dc("run", "--rm", "--no-deps", "check")
    for attempt in range(30):
        if b"ORBIT user=orbit track=" in subprocess.check_output(
            cmd + ["logs", "server"]
        ):
            break
        time.sleep(1)
    else:
        raise SystemExit("Missing Orbit scrobble")
finally:
    dc("down", "-v", "--remove-orphans")
