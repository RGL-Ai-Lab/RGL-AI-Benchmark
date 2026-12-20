#!/usr/bin/env python3
"""Repeatable synthetic literal-search benchmark; no user files scanned."""
import argparse
import hashlib
import json
from pathlib import Path
import shutil
import statistics
import subprocess
import tempfile
import time

def run(samples):
    rg=shutil.which("rg")
    if not rg: raise SystemExit("Install ripgrep first")
    with tempfile.TemporaryDirectory(prefix="rgl-search-") as tmp:
        root=Path(tmp)
        fixture={"src/a.txt":"RGL_MARKER\n","src/b.txt":"unrelated\n","docs/c.txt":"RGL_MARKER\n","docs/.hidden.txt":"RGL_MARKER\n"}
        for name,body in fixture.items():
            path=root/name; path.parent.mkdir(parents=True,exist_ok=True); path.write_text(body)
        def snapshot():
            return {name:hashlib.sha256((root/name).read_bytes()).hexdigest() for name in fixture}
        before=snapshot()
        def search(term,hidden=False):
            args=[rg,"--threads","2","--files-with-matches","--fixed-strings"]
            if hidden: args.append("--hidden")
            return subprocess.run(args+["--",term,"src","docs"],cwd=root,capture_output=True,text=True,timeout=10)
        expected={"src/a.txt","docs/c.txt"}
        times=[]
        for _ in range(samples):
            start=time.perf_counter(); result=search("RGL_MARKER"); times.append(time.perf_counter()-start)
            if result.returncode!=0 or set(result.stdout.splitlines())!=expected: raise RuntimeError("Search contract failed")
        hidden=search("RGL_MARKER",True)
        missing=search("ABSENT_MARKER")
        checks={"literal_search":True,"hidden_exclusion":True,"explicit_hidden":hidden.returncode==0 and set(hidden.stdout.splitlines())==expected|{"docs/.hidden.txt"},"no_match":missing.returncode==1,"sources_unchanged":before==snapshot()}
        if not all(checks.values()): raise RuntimeError(str(checks))
        return {"scope":"synthetic four-file fixture","tool":subprocess.check_output([rg,"--version"],text=True).splitlines()[0],"checks":checks,"samples":samples,"mean_ms":statistics.mean(times)*1000,"median_ms":statistics.median(times)*1000,"times_ms":[t*1000 for t in times]}
if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--samples",type=int,choices=range(1,101),default=5,metavar="1..100")
    print(json.dumps(run(p.parse_args().samples),indent=2))
