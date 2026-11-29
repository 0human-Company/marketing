#!/usr/bin/env python3
"""Read-only integrity/coverage/packet verifier. Python standard library only."""
import hashlib, json, pathlib, re, subprocess
R=pathlib.Path(__file__).resolve().parents[2]; K=R/'knowledge'
def read(p):return json.loads(p.read_text())
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def require(ok,msg):
 if not ok:raise SystemExit('FAIL: '+msg)
original=read(K/'evidence/originals.json')
base=original['revision']
for x in original['files']:
 p=R/x['path'];require(p.is_file() and sha(p)==x['sha256'],'original changed: '+x['path'])
 raw=subprocess.check_output(['git','show',base+':'+x['path']],cwd=R)
 require(hashlib.sha256(raw).hexdigest()==x['sha256'],'baseline mismatch: '+x['path'])
cov=read(K/'evidence/coverage.json'); require(len(cov['named_skills'])==116,'named skill count')
counts={}
for x in cov['named_skills']:counts[x['repo']]=counts.get(x['repo'],0)+1
require(sorted(counts.values())==[31,32,53],'named per-repo counts')
require({x['path'] for x in cov['archive']}=={x['path'] for x in original['files']},'archive ledger incomplete')
sources=read(K/'evidence/sources.json'); ids={x['id']:x for x in sources};require(len(ids)==len(sources),'duplicate source IDs')
for x in sources:
 require(len(x['revision'])==40 and len(x['sha256'])==64,'source pin/hash missing')
 require(x['lines'][0]>0 and x['lines'][1]>=x['lines'][0],'bad source range')
 if 'local_path' in x:require(sha(R/x['local_path'])==x['sha256'],'local source hash mismatch')
 # Exact source check uses sibling checkout if present; portable repo retains revision URL and direct hash.
 p=R.parent/x['repo'].replace('/','--')/x['path']
 if p.is_file():require(sha(p)==x['sha256'],'source hash mismatch: '+x['path'])
for x in cov['named_skills']:
 require(x['topic'] in read(K/'evidence/topic-map.json'),'unmapped skill')
 require(all(s in ids for s in x['selected_sources']),'missing coverage selection')
 p=R.parent/x['repo'].replace('/','--')/x['path']
 if p.is_file():require(sha(p)==x['sha256'],'named source hash mismatch')
require(sum(x['state']=='excluded' and x['path'].startswith('items/') for x in cov['archive'])==1,'company memo exclusion')
for p in K.rglob('*.md'):
 for target in re.findall(r'\]\(([^)]+)\)',p.read_text()):
  if target.startswith(('https://','http://','#','mailto:')):continue
  require((p.parent/target.split('#')[0]).resolve().exists(),f'broken link {p.relative_to(R)} -> {target}')
 require('/home/node/' not in p.read_text() and 'codex-home/sessions' not in p.read_text(),'private local path copied')
require(not list(K.rglob('SKILL.md')),'operational skill created')
packets=list((K/'packets').glob('*/manifest.json'));require(len(packets)==18,'packet count')
for p in packets:
 m=read(p);ask=K/m['ask'];require(len(ask.read_text())<=8000,'ask too long')
 require(len(m['attachments'])<=10,'attachment count')
 total=0
 for a in m['attachments']:
  q=(K/a).resolve();require(q.is_relative_to(K.resolve()) and q.is_file(),'attachment escape/missing')
  require(q.name!='compendium-v1.md' and not q.name.startswith('075-'),'excluded memo attachment')
  n=q.stat().st_size;require(n<=131072,'oversize attachment');total+=n
 require(total<=262144,'oversize packet')
 for sid in m['selected_sources']:require(sid in ids,'unknown packet source')
 # Excerpts must be exact selected original text, and only the3verified-MIT repositories.
 text=(p.parent/'excerpts.txt').read_text()
 for sid in m['selected_sources']:
  s=ids[sid]
  if s['repo']=='0human-Company/marketing':continue
  q=R.parent/s['repo'].replace('/','--')/s['path']
  if q.exists():
   a,z=s['lines'];exact='\n'.join(q.read_text().splitlines()[a-1:z])+'\n';require(exact in text,'excerpt mismatch')
for x in read(K/'evidence/licenses.json'):
 require(sha(K/x['notice'])==x['sha256'],'MIT notice changed')
# Exhaustive plan: every eligible byte exactly once, contiguous line-boundary ranges.
full=read(K/'packets/full-source-manifest.json'); units={u['source_id']:u for u in full['source_units']}; segments={}
for batch in full['batches']:
 require(len((K/batch['ask']).read_text())<=8000,'full ask too long')
 require(len(batch['attachments'])<=10,'full attachment count')
 require(sum(a['bytes'] for a in batch['attachments'])==batch['total_bytes']<=262144,'full total')
 for a in batch['attachments']:
  require(a['id'] not in segments,'duplicate segment assignment');segments[a['id']]=a
  require(a['bytes']<=131072,'full each attachment')
  q=R/a['path'];lines=q.read_bytes().splitlines(keepends=True);start,end=a['line_range'];raw=b''.join(lines[start-1:end])
  require(len(raw)==a['bytes'] and hashlib.sha256(raw).hexdigest()==a['sha256'],'segment exact bytes/hash')
  low,high=a['byte_range'];require(q.read_bytes()[low:high]==raw,'segment byte offset')
for u in units.values():
 q=R/u['path'];require(sha(q)==u['sha256'],'full source hash')
 if 'exact_raw_alias_of' in u:
  require(u['sha256']==units[u['exact_raw_alias_of']]['sha256'],'invalid raw alias');continue
 ss=[segments[x] for x in u['segments']];offset=0;line=1
 for a in ss:
  require(a['byte_range'][0]==offset and a['line_range'][0]==line,'gap/overlap in source ranges')
  offset=a['byte_range'][1];line=a['line_range'][1]+1
 require(offset==q.stat().st_size and line==u['lines']+1,'source not losslessly covered')
require(sum(a['bytes'] for a in segments.values())==full['totals']['unique_text_bytes'],'full unique byte total')
require({x['source_id'] for x in full['excluded']}|set(units)=={x['id'] for x in cov['archive']},'full plan missing original')
require(all(not u['path'].startswith('source/') and not (u['path'].startswith('items/') and pathlib.Path(u['path']).name.startswith('075-')) for u in units.values()),'full plan company memo/compendium leak')
wrappers=read(K/'evidence/wrapper-aliases.json');require(len(wrappers['mappings'])==629,'wrapper mapping coverage')
require(len(wrappers['upstream_raw_duplicate_groups'])==14,'upstream raw duplicate groups')
for group in wrappers['upstream_raw_duplicate_groups']:
 for item in group['files']:
  q=R.parent/item['repository'].replace('/','--')/item['path']
  if q.exists():require(sha(q)==group['sha256'],'raw duplicate source hash mismatch')
print(json.dumps({'result':'PASS','unchanged_originals':len(original['files']),'named_skills':counts,'selected_ranges':len(sources),'canonical_families':18,'packets':len(packets),'full_source_unique_bytes':full['totals']['unique_text_bytes'],'full_source_planned_batches':len(full['batches']),'wrapper_aliases':629,'upstream_raw_duplicate_groups':14,'limits':'Portable hashes/pins recorded; sibling-source hashes and excerpt equality checked when checkout available. No semantic completeness or live platform verification claimed.'},indent=2))
