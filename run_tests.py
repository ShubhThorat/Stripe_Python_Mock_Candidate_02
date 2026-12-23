"""Run visible examples plus hash-checked stress tests; standard library only."""
import argparse
import hashlib
import importlib
import importlib.util
import json
import pathlib
import subprocess
import sys
import contextlib
import io

ROOT = pathlib.Path(__file__).resolve().parent

def canonical(value, part):
    if type(value) is not list:
        raise TypeError("Return a list of tuples.")
    size = 4 if part == 4 else 3
    for row in value:
        if type(row) is not tuple or len(row) != size:
            raise TypeError(f"Each result must be a tuple of length {size}.")
        if any(type(s) is not str for s in row[:2]) or any(type(n) is not int for n in row[2:]):
            raise TypeError("Expected two string IDs followed by integer values.")
    return json.dumps(value,ensure_ascii=True,separators=(",",":"))

def digest(value, part, salt):
    return hashlib.sha256((salt+":"+canonical(value,part)).encode()).hexdigest()

def worker(path, part):
    # Isolate test execution so one candidate exception or infinite loop
    # does not stop all remaining tests. This is not a security sandbox.
    try:
        args=json.load(sys.stdin)
        spec=importlib.util.spec_from_file_location("submission",path)
        module=importlib.util.module_from_spec(spec)
        sys.path.insert(0,str(pathlib.Path(path).resolve().parent))
        with contextlib.redirect_stdout(io.StringIO()),contextlib.redirect_stderr(io.StringIO()):
            spec.loader.exec_module(module)
            value=getattr(module,f"part{part}")(*args)
        print(json.dumps({"value":canonical(value,part)}))
    except Exception as e:
        print(json.dumps({"error":f"{type(e).__name__}: {e}"}))

def execute(path,part,args,timeout):
    try:
        p=subprocess.run([sys.executable,str(__file__),"--worker",str(path),str(part)],
                         input=json.dumps(args),text=True,capture_output=True,timeout=timeout)
        if p.returncode:
            return None,f"process exit {p.returncode}"
        response=json.loads(p.stdout)
        return response.get("value"),response.get("error")
    except subprocess.TimeoutExpired:
        return None,"timeout"
    except Exception as e:
        return None,type(e).__name__

def main():
    from tests.case_inputs import make_case
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("part",type=int,choices=range(1,5))
    p.add_argument("--solution",type=pathlib.Path,default=ROOT/"solution.py")
    p.add_argument("--visible-only",action="store_true")
    p.add_argument("--only",action="store_true",help="Run just the requested part, without regression tests.")
    p.add_argument("--timeout",type=float,default=5)
    a=p.parse_args()
    if a.timeout<=0: p.error("--timeout must be positive")
    hashes=json.loads((ROOT/"tests"/"expected_hashes.json").read_text())
    passed=total=0
    for part in ([a.part] if a.only else range(1,a.part+1)):
        print(f"\nPart {part}",flush=True)
        subpassed=subtotal=0
        for label,args,expected in importlib.import_module(f"tests.visible_part{part}").CASES:
            total+=1;subtotal+=1
            actual,error=execute(a.solution.resolve(),part,args,a.timeout)
            ok=not error and actual==canonical(expected,part)
            passed+=ok;subpassed+=ok
            print(f"  {'PASS' if ok else 'FAIL'} example: {label}"+("" if ok else f" | {error or 'expected '+repr(expected)+'; got '+str(actual)}"))
        if not a.visible_only:
            for index,item in enumerate(hashes[str(part)]):
                total+=1;subtotal+=1
                actual,error=execute(a.solution.resolve(),part,make_case(part,index),a.timeout)
                ok=not error and actual is not None and hashlib.sha256((item["salt"]+":"+actual).encode()).hexdigest()==item["sha256"]
                passed+=ok;subpassed+=ok
                print(f"  {'PASS' if ok else 'FAIL'} concealed-output case {index+1:02d}"+("" if ok else " | "+(error.split(":")[0] if error else "incorrect output")))
        print(f"  Part {part}: {subpassed}/{subtotal}")
    print(f"\nTOTAL: {passed}/{total} passed")
    return int(passed!=total)

if __name__=="__main__":
    if len(sys.argv)==4 and sys.argv[1]=="--worker":
        worker(sys.argv[2],int(sys.argv[3]))
    else:
        raise SystemExit(main())
