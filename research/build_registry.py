"""Generate public evidence records from the integration's static files only."""
from pathlib import Path
import json

root = Path(__file__).resolve().parents[1]
src = root / 'custom_components/mango_tuya_local'
profile = json.loads((src / 'profile.json').read_text())
descriptions = json.loads((src / 'descriptions.json').read_text())['parameters']
routes = profile['routes']
assert len(routes) == len(descriptions) == 770
records = []
for r in routes:
    key = f"{r['group']}:{r['slot']}"
    d = descriptions[key]
    tag = r['tag_raw']
    options = profile['known_select_options'].get(key)
    evidence = {'label_inferred':'INFERRED','unverified':'UNKNOWN','verified_options':'VERIFIED'}[d['confidence']]
    hypothesis = {1:'Temperature family',8:'Speed family',14:'Minutes?',15:'Seconds?'}.get(tag)
    if r['flags_raw'] == 65 and tag == 1 and not r['scale_verified']:
        hypothesis = 'Temperature family, raw / 10 candidate'
    record = {k:r[k] for k in ('group','slot','id_hex','section','name','raw_lower','raw_upper','tag_raw','flags_raw')}
    record.update(purpose=d['description'], classification=evidence,
                  verified_scope='option codes' if options else ('scale' if r['scale_verified'] else None),
                  unit=None,raw_divisor=r['scale'] if r['scale_verified'] else None,
                  hypothesis=hypothesis,write_evidence=r['local_write_evidence'],
                  options=options,safety='No approved research write',dependencies=None,
                  measured_causal_effect=None,source=key)
    records.append(record)
assert len({r['source'] for r in records}) == 770
out = root / 'research/parameter_registry.json'
out.write_text(json.dumps(dict(sources=['custom_components/mango_tuya_local/profile.json','custom_components/mango_tuya_local/descriptions.json'],parameters=records),ensure_ascii=False,indent=1)+'\n')
lines = ['# Parameter metadata across 770 routes','',
         'The profile documents the fields. Their encoding is unresolved. Counts exclude placeholders.',
         'Tag 1 with flags 65 includes Cool Ctrl Cpst (verified divisor 10), Heat Ctrl Cpst, both heating and cooling load pairs and compensation labels. Heat Set Temp has tag 1 with flags 0. No blanket conversion is supported.',
         'Tag 8 groups speed labels. Tag 14 includes minute fields but also Unit Type. Tag 15 groups delays, control periods and protection timers. Minutes and seconds respectively remain hypotheses. Neither field authorizes writing.',
         'All 134 negative-capable ranges have bit 6 set, but 724 records have that bit. None of the 124 bit-7 records has a negative lower bound. These observations cannot decode permissions or signedness.']
for field in ('tag_raw','flags_raw'):
    lines += ['', '## '+field,'','|Value|Count|Negative lower|Fixed range|Examples|','|---|---|---|---|---|']
    for val in sorted({r[field] for r in routes}):
        rows = [r for r in routes if r[field] == val]
        lines.append('|{}|{}|{}|{}|{}|'.format(val,len(rows),sum(r['raw_lower']<0 for r in rows),sum(r['raw_lower']==r['raw_upper'] for r in rows),', '.join(r['name'] for r in rows[:5])))
(root/'docs/PARAMETER_TAG_MAPPING.md').write_text('\n'.join(lines)+'\n')
