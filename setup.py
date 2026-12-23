"""Environment preflight; run python setup.py. No packages are installed."""
import ast
import importlib
import json
import pathlib
import sys

ROOT=pathlib.Path(__file__).resolve().parent

def main():
    problems=[]
    def check(label,ok):
        print(f"[{'OK' if ok else 'FAIL'}] {label}")
        if not ok: problems.append(label)
    check(f"Python {sys.version.split()[0]} (requires 3.9+)",sys.version_info>=(3,9))
    for name in ("csv","datetime","collections","hashlib","json","subprocess","random"):
        try: importlib.import_module(name)
        except ImportError: check(f"standard library: {name}",False)
        else: check(f"standard library: {name}",True)
    for name in ["solution.py","run_tests.py","tests/__init__.py","tests/case_inputs.py","tests/expected_hashes.json"]+[f"questions/part{i}.md" for i in range(1,5)]+[f"tests/visible_part{i}.py" for i in range(1,5)]:
        check(f"file: {name}",(ROOT/name).is_file())
    try:
        funcs={n.name for n in ast.parse((ROOT/"solution.py").read_text()).body if isinstance(n,ast.FunctionDef)}
        check("solution signatures: part1..part4",all(f"part{i}" in funcs for i in range(1,5)))
        hashes=json.loads((ROOT/"tests"/"expected_hashes.json").read_text())
        check("120 SHA-256 commitments",all(len(hashes[str(i)])==30 and all(len(x["sha256"])==64 for x in hashes[str(i)]) for i in range(1,5)))
        from tests.case_inputs import make_case
        check("deterministic case generator",all(len(make_case(i,0))==[0,2,2,4,5][i] for i in range(1,5)))
    except Exception as e:
        check(f"assessment validation: {e}",False)
    print("\n"+("Ready. Run python run_tests.py 1 to start." if not problems else "Resolve failed checks before starting."))
    print("External packages required: none.")
    return int(bool(problems))

if __name__=="__main__": raise SystemExit(main())
