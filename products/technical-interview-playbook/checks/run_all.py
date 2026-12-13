"""Runs every chapter check in turn. From the repo root: python3 products/technical-interview-playbook/checks/run_all.py"""
import pathlib, subprocess, sys
HERE = pathlib.Path(__file__).resolve().parent
ok = True
for p in sorted(HERE.glob("check_ch*.py")):
    r = subprocess.run([sys.executable, str(p)], capture_output=True, text=True)
    print(r.stdout.strip() or r.stderr.strip())
    ok &= r.returncode == 0
print("PLAYBOOK CHECKS: ALL OK" if ok else "PLAYBOOK CHECKS: FAIL")
sys.exit(0 if ok else 1)
