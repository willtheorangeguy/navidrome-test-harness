from pathlib import Path
import os, subprocess as sp, zipfile, shutil

out = Path("runtime/build") / os.environ["RUN"]
out.mkdir(parents=True, exist_ok=True)
src = out.parent / (out.name + "-src")
if not src.exists():
    sp.run(
        [
            "git",
            "clone",
            "-q",
            "--depth",
            "1",
            "--branch",
            "v0.65.0",
            "https://github.com/navidrome/navidrome.git",
            str(src),
        ],
        check=True,
    )
assert (
    sp.check_output(["git", "-C", str(src), "rev-parse", "HEAD"], text=True).strip()
    == "b2debbb31c4c75cfede0c9f757c1abd03de476d4"
)
folder = src / "plugins/testdata/test-scrobbler"
shutil.copyfile("reference/main.go", folder / "main.go")
sp.run(
    ["go", "build", "-buildmode=c-shared", "-o", "plugin.wasm", "main.go"],
    cwd=folder,
    env={**os.environ, "GOOS": "wasip1", "GOARCH": "wasm"},
    check=True,
)
with zipfile.ZipFile(out / "orbit.ndp", "w") as z:
    z.write(folder / "plugin.wasm", "plugin.wasm")
    z.write("reference/manifest.json", "manifest.json")
