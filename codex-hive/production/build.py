"""Small native production driver. Run only on reviewed source and verifier code."""
import hashlib
import json
import os
from pathlib import Path
import platform
import re
import shutil
import statistics
import subprocess
import sys
import tempfile
import time


def require(ok, message):
    if not ok:
        raise RuntimeError(message)


def sha(data):
    return hashlib.sha256(data).hexdigest()


def checked_inputs(root):
    # Normalize only text inputs so Windows checkout line endings are immaterial.
    require(not (root/'SHA256SUMS').is_symlink(), 'unexpected link')
    files = {}
    for line in (root/'SHA256SUMS').read_text().splitlines():
        digest, name = line.split('  ', 1)
        require(re.fullmatch(r'[a-zA-Z0-9_][a-zA-Z0-9_.-]*', name) and name not in files,
                'unsafe or duplicate input')
        path = root/name
        require(not path.is_symlink(), 'unexpected link')
        data = path.read_bytes().replace(b'\r\n', b'\n')
        require(sha(data) == digest, 'integrity failure: '+name)
        files[name] = data
    spec = json.loads(files['manifest.json'])
    require(re.fullmatch(r'[a-zA-Z][a-zA-Z0-9_-]*', spec['name']), 'invalid name')
    require(set(files) == {'manifest.json', spec['verifier'], *spec['sources']}, 'input set mismatch')
    require(all(p.endswith('.cpp') for p in spec['sources']), 'expected C++ sources')
    require(5 <= spec['repetitions'] <= 50 and 1 <= spec['timeout_seconds'] <= 60, 'limits')
    return spec, files


def expect_rejection(fn, marker):
    try:
        fn()
    except RuntimeError as e:
        if marker in str(e):
            return
        raise
    raise RuntimeError('fault was accepted: '+marker)


def same(a, b):
    require(a == b, 'binary mismatch')


def profile_gate(times, limit):
    require(statistics.median(times) <= limit, 'latency regression')


def main():
    root = Path(sys.argv[1]).resolve()
    out = Path(sys.argv[2]).resolve()
    require(not out.exists(), 'output must be a new directory')
    spec, files = checked_inputs(root)
    win = os.name == 'nt'
    name = spec['name'] + ('.exe' if win else '')
    compiler = shutil.which('cl.exe' if win else 'g++')
    require(compiler, 'compiler missing: use an x64 developer shell on Windows')
    version = subprocess.run([compiler]+([] if win else ['--version']), capture_output=True,
                             timeout=10)
    lines = (version.stderr + b'\n' + version.stdout).decode(errors='replace').splitlines()
    banner = next((line.strip() for line in lines if re.search(r'\d+\.\d+\.\d+', line)), '')
    require(banner, 'cannot identify compiler version')
    compiler_digest = sha(Path(compiler).read_bytes())
    flags = (['/nologo','/std:c++20','/W4','/WX','/permissive-','/O2','/MT','/EHsc',
              '/Brepro',*spec['sources'],'/Fe:'+name,'/link','/INCREMENTAL:NO','/Brepro']
             if win else ['-std=c++20','-O2','-Wall','-Wextra','-Wconversion','-Wshadow',
                          '-Werror','-pedantic-errors','-static','-s','-Wl,--build-id=none',
                          *spec['sources'],'-o',name])
    print('Compiler:', banner, flush=True)
    with tempfile.TemporaryDirectory() as tmp:
        work = Path(tmp)
        def stage(label):
            d = work/label
            d.mkdir()
            for path, data in files.items():
                (d/path).write_bytes(data)
            return d
        damaged = stage('corrupt')
        shutil.copyfile(root/'SHA256SUMS', damaged/'SHA256SUMS')
        with (damaged/spec['sources'][0]).open('ab') as f:
            f.write(b' ')
        expect_rejection(lambda: checked_inputs(damaged), 'integrity failure')
        builds = []
        for i in range(2):
            if i:
                time.sleep(1.1)
            d = stage('build-'+str(i))
            subprocess.run([compiler,*flags], cwd=d, check=True, timeout=90,
                           env=dict(os.environ, SOURCE_DATE_EPOCH='1700000000'))
            builds.append(d/name)
        exe = builds[0]
        binary = exe.read_bytes()
        require(len(binary)>64 and binary.startswith(b'MZ' if win else b'\x7fELF'), 'wrong format')
        same(binary, builds[1].read_bytes())
        expect_rejection(lambda: same(binary, binary[:-1]), 'binary mismatch')
        print('Matching fresh builds:',sha(binary),flush=True)
        def oracle(app, *args):
            return subprocess.check_output([sys.executable,'-I',str(app.parent/spec['verifier']),
                                            str(app),*args],cwd=app.parent,timeout=120)
        results = [json.loads(oracle(app)) for app in builds]
        require(results[0] == results[1] and results[0]['checks']>0, 'verification disagreement')
        print('Independent oracle per build:',results[0],flush=True)
        workload = oracle(exe,'--profile-data',str(spec['profile_rows']))
        require(bool(workload),'empty workload')
        samples = []
        for i in range(spec['repetitions']+2):
            start = time.perf_counter_ns()
            record = subprocess.check_output([str(exe),*spec['profile_args']],input=workload,
                                             timeout=spec['timeout_seconds'],cwd=exe.parent)
            elapsed = (time.perf_counter_ns()-start)/1e6
            if i == 0:
                baseline = record
            require(record and record==baseline,'unstable profile output')
            if i>=2:
                samples.append(round(elapsed,4))
        limit = spec['max_median_ms']
        expect_rejection(lambda: profile_gate([limit+1]*5,limit), 'latency regression')
        profile_gate(samples,limit)
        for app in builds:
            same(binary,app.read_bytes())
        receipt = dict(app=name,revision=os.getenv('GITHUB_SHA','workspace'),
                       machine=platform.machine(),os=platform.system(),compiler=banner,compiler_sha256=compiler_digest,flags=flags,
                       driver_sha256=sha(Path(__file__).read_bytes()),python=platform.python_version(),
                       inputs={p:sha(v) for p,v in files.items()},sha256=sha(binary),
                       builds_matched=2,verification=results[0],profile_input_sha256=sha(workload),
                       profile_ms=samples,median_ms=statistics.median(samples),max_ms=max(samples),
                       negative_tests=['changed source','truncated binary','synthetic latency breach'])
        print('End-to-end median ms:',receipt['median_ms'],'max:',receipt['max_ms'],flush=True)
        out.mkdir()
        (out/name).write_bytes(binary)
        (out/name).chmod(0o755)
        (out/'receipt.json').write_text(json.dumps(receipt,indent=2)+'\n',encoding='utf8')
        (out/'SHA256SUMS').write_bytes(''.join(sha((out/f).read_bytes())+'  '+f+'\n'
                                                 for f in [name,'receipt.json']).encode())


if __name__ == '__main__':
    main()
