from pathlib import Path
import secrets
import shutil
import subprocess

secret = Path("/auth/secret")
if not secret.exists():
    secret.write_text(secrets.token_hex(16))
    secret.chmod(0o600)
for artifact in Path("/payload").glob("*"):
    shutil.copy2(artifact, "/plugins")
subprocess.run(["sh", "/generate.sh"], check=True)
