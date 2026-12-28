from pathlib import Path
import json,re,hashlib,xml.etree.ElementTree as ET
root=Path(__file__).resolve().parents[1]
s=root/'skills/ken-evidence-engineering'
def check(ok, label):
    if not ok: raise AssertionError(label)
    print('PASS',label)
check((s/'SKILL.md').read_text(encoding='utf-8').startswith('---\nname: ken-evidence-engineering\n'),'skill metadata')
check(len(re.findall(r'^## \d\d\.',(s/'references/PRINCIPLES.md').read_text(encoding='utf-8'),re.M))==16,'16 distinct sections')
prompt=(s/'references/PROMPT.md').read_bytes()
check(len(prompt)==635 and hashlib.sha256(prompt).hexdigest()=='4b005714ab4271f22896a91f79fb8066b9d816b2ba4ee9b79c0a41951b67f8c7','exact tested compact prompt')
check((s/'references/PROMPT.en.md').is_file(),'English prompt')
b=json.loads((root/'benchmarks/results.json').read_text(encoding='utf-8'))['codex'];a,c=b['A'],b['B']
check(a['passed']==c['passed']==35 and b['trials_per_arm']==1,'benchmark correctness and caveat')
check(round(100*(1-(c['input']+c['output'])/(a['input']+a['output'])),2)==49.34,'token delta')
check(round(100*(1-c['seconds']/a['seconds']),2)==17.12,'time delta')
for name in ['hero','workflow','benchmark']: ET.parse(root/f'assets/{name}.svg')
check(True,'three valid SVG assets')
check((root/'assets/ken-comparison.mp4').stat().st_size>1_000_000,'video present')
for readme in ['README.md','README.en.md']:
    t=(root/readme).read_text(encoding='utf-8')
    local=[x for x in re.findall(r'\]\(([^)]+)\)',t) if '://' not in x]
    check(all((root/x).is_file() for x in local),readme+' local links')
print('ALL VALIDATION CHECKS PASSED')
