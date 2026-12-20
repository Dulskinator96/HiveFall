"""External oracle uses order statistics and plain integer arithmetic."""
import json
import math
from pathlib import Path
import random
import subprocess
import sys
import tempfile

exe = str(Path(sys.argv[1]).resolve())
checks = 0
if len(sys.argv) == 4 and sys.argv[2] == "--profile-data":
    rng = random.Random(73)
    sys.stdout.buffer.write(b"".join(b"%d\n" % rng.randrange(3000, 17000) for _ in range(int(sys.argv[3]))))
    sys.exit(0)


def run(data, status, *args):
    global checks
    p = subprocess.run([exe, *args], input=data, capture_output=True, timeout=10)
    if p.returncode != status or (status == 2 and (p.stdout or not p.stderr)):
        raise RuntimeError((checks, args, data[:60], p.returncode, p.stdout[:500], p.stderr[:600]))
    checks += 1
    return p.stdout


def check(values, budget=16667, ending=b'\n'):
    ordered = sorted(values)
    n = len(values)
    def percentile(p):
        return ordered[math.ceil(n * p / 100)-1]
    ref = dict(frames=n, total_us=sum(values), budget_us=budget, max_us=max(values),
               over_budget=sum(t > budget for t in values),
               p50_us=percentile(50), p95_us=percentile(95), p99_us=percentile(99))
    ref['pass'] = ref['p95_us'] <= budget
    data = b'\n'.join(str(t).encode() for t in values) + ending
    args = [] if budget == 16667 else ['--budget-us', str(budget)]
    actual = json.loads(run(data, int(not ref['pass']), *args))
    if actual != ref:
        raise RuntimeError((ref, actual))


check([1], ending=b'')
check([16667]*19 + [60000000])
check([16667]*18 + [60000000]*2)
check([60000000]*100, 60000000)
check([1000, 1500, 1700], 1600)
rng = random.Random(804)
for count in (2, 3, 17, 19, 20, 21, 99, 100, 101, 255, 1024, 4099):
    check([rng.randrange(1, 20000) for _ in range(count)])
for bad in (b'', b'0', b'-5', b'2.1', b'7x', b'7\x00x', b'123\n\n5', b'60000001',
            b'99999999999999999999999999', b'2'*40, b'300\nNaN', b'7\n\x1a8', b'1\n'*1000001):
    run(bad, 2)
for args in [('--budget-us',), ('--budget-us', '0'), ('--budget-us','-1'), ('-', 'extra')]:
    run(b'1\n', 2, *args)
with tempfile.TemporaryDirectory() as folder:
    path = Path(folder)/'trace input.txt'
    run(b'', 2, str(path))
    path.write_bytes(b'100\r\n200\r\n')
    if run(b'', 0, str(path)) != run(b'100\n200\n', 0, '-'):
        raise RuntimeError("file and pipe disagree")
print(json.dumps(dict(checks=checks, invalid=18, oracle='nearest-rank', regression='rejected')))
