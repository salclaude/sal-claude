import sys,os,subprocess
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from gen import *
from videos import V
os.makedirs(ROOT+"/out",exist_ok=True)
for v in V:
    if str(v["n"]) not in sys.argv[1:]: continue
    t=build(v); out=f"{ROOT}/out/{v['n']:02d}_{v['slug']}.mp4"
    r=subprocess.run(["npx","hyperframes","render",ROOT+"/proj","-o",out,"--quality","delivery","--workers","4","--quiet"],cwd=ROOT+"/hf",capture_output=True,text=True)
    print(v["n"],t,os.path.exists(out) and os.path.getsize(out)//1000000, "" if r.returncode==0 else r.stdout[-1500:]+r.stderr[-1500:],flush=True)
