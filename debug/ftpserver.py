"""Tiny FTP server farm for testing lftp behavior in CI (debug only).

Starts two servers sharing user testuser/testpass with root /tmp/ftproot:
  - 127.0.0.1:2121  plain FTP
  - 127.0.0.1:2122  explicit FTPS (AUTH TLS upgrade on port 2122)

A self-signed cert is generated at runtime if missing.
"""

import os
import threading
import time

os.makedirs("/tmp/ftproot", exist_ok=True)
os.makedirs("/tmp/certs", exist_ok=True)

CERT = "/tmp/certs/cert.pem"
KEY = "/tmp/certs/key.pem"
if not os.path.exists(CERT):
    # Fixed literal args, no external input: debug-only cert generation.
    import subprocess

    subprocess.run(
        [
            "openssl", "req", "-x509", "-newkey", "rsa:2048",
            "-keyout", KEY, "-out", CERT, "-days", "1", "-nodes",
            "-subj", "/CN=127.0.0.1",
        ],
        check=False,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )

from pyftpdlib.authorizers import DummyAuthorizer
from pyftpdlib.handlers import FTPHandler, TLS_FTPHandler
from pyftpdlib.servers import FTPServer


def make_server(port, tls):
    auth = DummyAuthorizer()
    auth.add_user("testuser", "testpass", "/tmp/ftproot", perm="elradfmwMT")
    # Tricky password with ; and " to test lftp command-string quoting.
    auth.add_user("tricky", 'p@ss;w"ord', "/tmp/ftproot", perm="elradfmwMT")
    if tls:
        handler = TLS_FTPHandler
        handler.certfile = CERT
        handler.keyfile = KEY
        handler.tls_control_required = False  # explicit AUTH TLS
        handler.tls_data_required = False
    else:
        handler = FTPHandler
    handler.authorizer = auth
    handler.passive_ports = range(50000, 50200)
    return FTPServer(("127.0.0.1", port), handler)


servers = [make_server(2121, False), make_server(2122, True)]
for s in servers:
    threading.Thread(target=s.serve_forever, daemon=True).start()

print("FTP servers up: 2121 (plain), 2122 (explicit TLS)", flush=True)
time.sleep(3600)