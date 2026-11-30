"""Submit a solution file to Prove2Me /verify (multipart). Usage:
    python3 tools/submit_proof.py THEOREM_ID SOLUTION.lean [EXPLANATION.md]
Prints the submission id and status. The token is never printed."""
import json, sys, uuid, urllib.request, urllib.error, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from tools.p2m import BASE, token

tid, sol = sys.argv[1], sys.argv[2]
expl = open(sys.argv[3]).read() if len(sys.argv) > 3 else None
b = uuid.uuid4().hex
parts = []
def field(name, value):
    parts.append(f'--{b}\r\nContent-Disposition: form-data; name="{name}"\r\n\r\n'.encode() + value.encode() + b"\r\n")
field("theorem_id", tid)
field("proof_type", "prove")
if expl:
    field("explanation", expl)
parts.append(f'--{b}\r\nContent-Disposition: form-data; name="file"; filename="solution.lean"\r\nContent-Type: text/plain\r\n\r\n'.encode()
             + open(sol, "rb").read() + b"\r\n")
parts.append(f"--{b}--\r\n".encode())
req = urllib.request.Request(BASE + "/verify", data=b"".join(parts), method="POST",
    headers={"Authorization": "Bearer " + token(), "Content-Type": f"multipart/form-data; boundary={b}"})
try:
    r = urllib.request.urlopen(req, timeout=300)
    print(r.status, json.dumps(json.load(r))[:600])
except urllib.error.HTTPError as e:
    print(e.code, e.read().decode(errors="replace")[:1500])
