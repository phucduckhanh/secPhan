#!/usr/bin/env python3
"""Validate secPhan and package Pine source; this is NOT a Pine compiler."""
import argparse
import hashlib
import json
import re
import shutil
import subprocess
import sys
import zipfile
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]

def sha(path): return hashlib.sha256(path.read_bytes()).hexdigest()
def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--output',type=Path,default=ROOT/'out')
    ap.add_argument('--require-native',action='store_true')
    args=ap.parse_args()
    source=ROOT/'tradingview/secPhan.pine'; pine=source.read_text()
    version=re.search(r'indicator\("secPhan v([0-9]+\.[0-9]+\.[0-9]+)"',pine).group(1)
    for file,needle in [('docs/LOGIC.md','Phiên bản: v'+version),('README.md','v'+version),('docs/LICH-SU.md','## '+version+' —'),('tradingview/secPhan.pine','secPhan ver '+version)]:
        if needle not in (ROOT/file).read_text(): raise SystemExit('Version mismatch: '+file)
    subprocess.run([sys.executable,'-m','unittest','discover','-s','kiem-thu/chi-bao','-v'],cwd=ROOT,check=True)
    receipt=ROOT/('kiem-thu/chi-bao/native-'+version+'.json')
    native=json.loads(receipt.read_text()) if receipt.exists() else {'status':'pending'}
    native_matches=native.get('status')=='passed' and native.get('pine_sha256')==sha(source)
    if args.require_native and not native_matches: raise SystemExit('Native Pine validation missing or source hash changed')
    out=args.output.resolve(); out.mkdir(parents=True,exist_ok=True)
    stem='secPhan-'+version
    files={source:stem+'-TradingView.txt',ROOT/'docs/LOGIC.md':stem+'-LOGIC.md',ROOT/'docs/HUONG-DAN.md':stem+'-HUONG-DAN.md',ROOT/'docs/NGUON-DU-LIEU.md':stem+'-NGUON-DU-LIEU.md',ROOT/'docs/CHAT-LUONG-1.3.0.md':stem+'-CHAT-LUONG.md',ROOT/'README.md':'README.md'}
    if receipt.exists(): files[receipt]=stem+'-native-validation.json'
    staging=out/(stem+'-package'); staging.mkdir(exist_ok=True)
    # Only recreate the known package directory; never touch historical releases.
    for path in staging.iterdir():
        if path.is_file(): path.unlink()
    for src,name in files.items(): shutil.copyfile(src,staging/name)
    commit=subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT,text=True).strip()
    dirty=bool(subprocess.check_output(['git','status','--porcelain'],cwd=ROOT,text=True).strip())
    manifest={'version':version,'git_commit':commit,'working_tree_dirty':dirty,'kind':'Pine v6 source bundle; compile in TradingView','python_tests':'passed','native_pine_hash_matches':native_matches,'sha256':{p.name:sha(p) for p in sorted(staging.iterdir()) if p.is_file()}}
    (staging/'manifest.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n')
    archive=out/(stem+'-TradingView.zip')
    with zipfile.ZipFile(archive,'w',zipfile.ZIP_DEFLATED) as z:
        for p in sorted(staging.iterdir()): z.write(p,stem+'/'+p.name)
    for name in [stem+'-TradingView.txt','manifest.json']: shutil.copyfile(staging/name,out/(stem+'-manifest.json' if name=='manifest.json' else name))
    (out/(stem+'-SHA256SUMS.txt')).write_text(''.join(sha(p)+'  '+p.name+'\n' for p in [archive,out/(stem+'-TradingView.txt'),out/(stem+'-manifest.json')]))
    print(json.dumps({'version':version,'archive':str(archive),'native_pine_hash_matches':native_matches,'working_tree_dirty':dirty},ensure_ascii=False))
if __name__=='__main__': main()
