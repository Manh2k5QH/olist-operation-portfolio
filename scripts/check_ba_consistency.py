"""Check that authored BA views preserve the canonical requirement contracts."""
from pathlib import Path
import json
import re

ROOT=Path(__file__).resolve().parents[1]

def check(root=ROOT):
    doc=json.loads((root/'docs/10_RTM.json').read_text(encoding='utf-8'))
    rows=doc['requirements']
    assert len(rows)==15
    for key,prefix in [('requirement_id','REQ'),('story_id','US'),('rule_id','BR'),('acceptance_id','AC')]:
        assert {r[key] for r in rows}=={f'{prefix}-{i:03}' for i in range(1,16)},key
    stories=(root/'docs/08_user_stories.md').read_text(encoding='utf-8')
    matrix=(root/'docs/10_RTM.md').read_text(encoding='utf-8')
    rules=(root/'docs/09_business_rules.md').read_text(encoding='utf-8')
    stakeholders=(root/'docs/02_stakeholders_raci.md').read_text(encoding='utf-8')
    findings=(root/'docs/06_findings_log.md').read_text(encoding='utf-8')
    governance=(root/'docs/19_decision_and_acceptance.md').read_text(encoding='utf-8')
    errors=[]
    for ident in [f'NFR-{i:03}' for i in range(1,7)]+[f'TR-{i:03}' for i in range(1,4)]+[f'D-{i:03}' for i in range(1,4)]:
        if ident not in governance:errors.append(f'{ident}: missing decision or acceptance record')
    for r in rows:
        ident=r['story_id']
        found=re.search(r'^## '+ident+r'\b.*?(?=^## |\Z)',stories,re.M|re.S)
        if not found:errors.append(f'{ident}: missing story');continue
        block=found[0]
        if r['evidence_status'] not in block:errors.append(f'{ident}: evidence status differs from canonical register')
        if not all(r.get(k,'').strip() for k in ('actor','need','business_value')):
            errors.append(f'{ident}: actor/need/business value not defined canonically')
        elif f"As a {r['actor']}, I want {r['need']} so that {r['business_value']}." not in block:
            errors.append(f'{ident}: business-value statement differs from canonical fields')
        if 'decision described by REQ-' in block:errors.append(f'{ident}: placeholder business value')
        for label,key in [('Given','given'),('When','when'),('Then','then')]:
            if f'{label} {r[key]}' not in block:errors.append(f'{ident}: changed {label} contract')
        for key in ('requirement_id','rule_id','stakeholder_id'):
            if r[key] not in block:errors.append(f'{ident}: missing {key} link')
        if r['rule_id'] not in rules or r['stakeholder_id'] not in stakeholders:errors.append(f'{ident}: missing rule or stakeholder target')
        if any(fid not in findings for fid in r['finding_ids']):errors.append(f'{ident}: missing finding target')
        if r['requirement_id'] not in matrix or r['evidence_status'] not in matrix:errors.append(f'{ident}: RTM projection differs')
        path=r.get('sql_artifact')
        if path and not (root/path).exists():errors.append(f'{ident}: missing SQL artifact')
        target=r.get('uat_artifact','').split('#')[0]
        if not target or not (root/target).exists():errors.append(f'{ident}: missing UAT target')
    assert not errors,'\n'.join(errors)
    print('PASS: 15 canonical requirements/stories/contracts agree; 3 decisions and 9 NFR/transition records are present')

if __name__=='__main__':check()
