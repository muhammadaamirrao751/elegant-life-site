"""Run each calculator's own code on the example inputs in calcguides and save the answers (needs Node).
Usage: python calcexamples.py   (run after changing a calculator or an `ex` block, then commit calcexamples.json)"""
import json, os, subprocess, sys, tempfile

import calcguides, toolbox

HERE = os.path.dirname(os.path.abspath(__file__))
JS = os.path.join(os.path.dirname(HERE), "assets", "toolbox.js")


def main():
    guides = calcguides.load()
    jobs = {}
    for _, _, items in toolbox.GROUPS:
        for slug, name, desc, what, how, fields, code in items:
            ex = (guides.get(slug) or {}).get("ex")
            if ex is None:
                continue
            vals, labels = {}, []
            for i, label, kind, value in fields:
                if kind == "select":
                    default = value[0][0] if value else ""
                    opts = dict(value)
                    v = ex.get(i, default)
                    show = opts.get(v, v)
                elif kind == "check":
                    v = ex.get(i, value)
                    show = "Yes" if v else "No"
                else:
                    v = ex.get(i, value)
                    show = str(v).replace("\n", " / ")
                vals[i] = v
                if kind != "select" or i in ("from", "to") or True:
                    labels.append([label, show])
            jobs[slug] = {"code": code, "vals": vals, "labels": labels, "kinds": {f[0]: f[2] for f in fields}}
    runner = r"""
const vm=require('vm'),fs=require('fs');
const ctx={console,Math,Date,crypto:require('crypto').webcrypto,Uint32Array,document:{getElementById(){return null}},location:{}};
vm.createContext(ctx);vm.runInContext(fs.readFileSync(process.argv[2],'utf8'),ctx);
const jobs=JSON.parse(fs.readFileSync(process.argv[3],'utf8'));const out={};
for(const [slug,j] of Object.entries(jobs)){
  const v={};for(const [k,x] of Object.entries(j.vals)){const kd=j.kinds[k];
    v[k]=kd==='date'?Date.parse(x+'T00:00:00Z'):kd==='number'?+x:x;}
  ctx.__v=v;ctx.__c=j.code;
  const rows=vm.runInContext('(new Function("v",__c))(__v)',ctx);
  out[slug]={ins:j.labels,outs:rows.map(r=>[String(r[0]),String(r[1])])};
}
fs.writeFileSync(process.argv[4],JSON.stringify(out,null,1));
"""
    with tempfile.TemporaryDirectory() as d:
        r, j, o = (os.path.join(d, n) for n in ("run.js", "jobs.json", "out.json"))
        open(r, "w", encoding="utf-8").write(runner)
        json.dump(jobs, open(j, "w", encoding="utf-8"))
        subprocess.run(["node", r, JS, j, o], check=True)
        res = json.load(open(o, encoding="utf-8"))
    json.dump(res, open(calcguides.EXAMPLES, "w", encoding="utf-8"), indent=1, ensure_ascii=False)
    print("examples:", len(res))


if __name__ == "__main__":
    main()
