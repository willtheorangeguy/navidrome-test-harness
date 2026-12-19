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


data = json.load(open("/client/input.json"))
args = dict(
    u="orbit",
    p=data["token"],
    c="orbit",
    v="1.16.1",
    f="json",
    id=data["expected"][0],
    submission="true",
)
assert (
    call("/rest/scrobble?" + url.urlencode(args))["subsonic-response"]["status"] == "ok"
)
