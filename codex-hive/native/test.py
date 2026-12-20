"""Pass the JavaScript trajectory and deliberately damaged copies to the C++ validator."""
import pathlib, subprocess, sys

here = pathlib.Path(__file__).resolve().parent
rows = subprocess.check_output(['node', str(here/'route.js')], text=True).splitlines()
exe = str(pathlib.Path(sys.argv[1]).resolve())

def check(data, reason=None):
    run = subprocess.run([exe], input='\n'.join(data)+'\n', capture_output=True, text=True, timeout=10)
    if reason is None:
        if run.returncode or not run.stdout.startswith('PASS '):
            raise RuntimeError(run.stderr or "no evidence")
        print(run.stdout.strip())
    elif run.returncode != 1 or run.stderr.split(' at sample ')[0] not in reason.split('|'):
        raise RuntimeError((reason,run.returncode,run.stderr))
    else:
        print("Rejected",run.stderr.strip())

check(rows)
check(rows[:-1],'coverage')
for field, value, reason in [(0,'7','clock'),(1,'9','bounds'),(1,'1.15','collision'),
                              (2,'NaN','format|nonfinite'),(3,'1.5','motion'),(4,'.8','bounds')]:
    data = rows.copy()
    i = 1100 if field != 1 else 940
    cells = data[i].split()
    cells[field] = value
    data[i] = ' '.join(cells)
    check(data,reason)
check(rows+['malformed'],'format')
check(rows)
