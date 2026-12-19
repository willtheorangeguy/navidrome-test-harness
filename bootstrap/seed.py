import json, os, time, urllib.request as http, urllib.parse as url
from pathlib import Path

root = os.environ["SERVER_URL"]
client = Path("/client")
headers = {}


def call(path, data=None, method=None):
    req = http.Request(
        root + path,
        None if data is None else json.dumps(data).encode(),
        {"Content-Type": "application/json", **headers},
        method=method,
    )
    with http.urlopen(req, timeout=10) as response:
        b = response.read()
        return json.loads(b) if b.startswith((b"{", b"[")) else b


def wait(label, fn, seconds=180):
    deadline = time.monotonic() + seconds
    error = "empty"
    while time.monotonic() < deadline:
        try:
            value = fn()
            if value:
                return value
        except Exception as e:
            error = type(e).__name__ + str(getattr(e, "code", ""))
        time.sleep(2)
    raise SystemExit(label + " failed " + error)


def save(expected, token=""):
    (client / "input.json").write_text(json.dumps(dict(expected=expected, token=token)))


pwd = Path("/secret").read_text()
wait("bootstrap", lambda: call("/ping") or True)
try:
    call("/auth/createAdmin", dict(username="orbit", password=pwd))
except http.HTTPError:
    pass


def sub(path, **args):
    return call(
        "/rest/"
        + path
        + "?"
        + url.urlencode(dict(u="orbit", p=pwd, c="orbit", v="1.16.1", f="json", **args))
    )["subsonic-response"]


(client / "version").write_text(sub("ping")["serverVersion"])
sub("startScan")


def tracks():
    rows = sub("search3", query="")["searchResult3"]["song"]
    if {r["album"] for r in rows} == {"Blue Harbor"} and sorted(
        r["title"] for r in rows
    ) == ["Dawn", "Dusk"]:
        return sorted(r["id"] for r in rows)


save(wait("missing tracks", tracks, 300), pwd)
