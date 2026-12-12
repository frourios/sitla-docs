# SPDX-License-Identifier: Apache-2.0
"""Independent signatures, definition integrity, bounded semantics and old/new evidence.
Unsigned selection metadata does not attest holder approval or provider settlement.
"""
import hashlib
import json
import sys
from pathlib import Path
from verify_complete_vc_pqc import verify_complete_vc, decode
from verify_did_history_v4 import verify as verify_history, root, digest
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'reference'))
from schema_semantics import canonical, validate
base=Path(__file__).resolve().parents[1]/'artifacts/portable-state-v3'
def sha(s): return hashlib.sha3_512(s.encode()).hexdigest()
def original(item,now):
    a=item['authority']; g=a['authorization']
    assert g['payload']['purpose'] in ('credential-issuance','sitla-online-registration')
    document=a.get('document') or {**root(a['descriptor']), 'licenses':['CC0-1.0'], 'history':dict(profile='sitla-did-history/4',coverage='subset',rootDescriptor=a['descriptor'],rootTransitions=[],keyHistories=[dict(rootDescriptor=a['descriptor'],series=g['payload']['authorization_series_id'],records=[g],headDigest=digest(g))])}
    verify_history(document,document['id'])
    h=decode(item['secured'].split('.')[0]); g=a['authorization']
    assert any(g in s['records'] for s in document['history']['keyHistories'])
    key=next(k for k in g['payload']['keys'] if k['id']==h['kid'] and k['role']=='assertion')
    p=verify_complete_vc(item['secured'],dict(kty='AKP',alg='ML-DSA-65',pub=key['public_key'],kid=key['id']),now)
    assert p['issuer']==document['id']
    if 'contentHash' in item: assert sha(item['secured'])==item['contentHash']
    return {k:v for k,v in p.items() if k not in ('iss','sub','vct','jti','iat','exp','nbf')}
def definition(item,now):
    import base64
    vc=original(item,now); d=vc['credentialSubject']['jsonSchema']; b=canonical(d)
    assert item['reference']==dict(id='urn:sitla:schema:sha3-512:'+sha(b),type='JsonSchema',digestSRI='sha384-'+base64.b64encode(hashlib.sha384(b.encode()).digest()).decode())
    return d
f=json.loads((base/'work-evidence.json').read_text()); defs=[definition(s,f['now']) for s in f['schemas']]
assert f['lock']['semanticsProfile']=='sitla-json-schema/2' and 'engineProfile' not in f['lock']
assert f['schemas'][0]['reference']!=f['schemas'][1]['reference']
for item in f['originals']:
    vc=original(item,f['now']); index=0 if item['version']=='adopted' else 1
    assert vc['credentialSchema']==f['schemas'][index]['reference']
    assert validate(defs[index],vc), item['role']
for a in f['adopted']:
    old=next(o for o in f['originals'] if o['role']==a['role'] and o['version']=='adopted')
    new=next(o for o in f['originals'] if o['role']==a['role'] and o['version']=='reissued')
    assert a['contentHash']==old['contentHash']!=new['contentHash']
bad=dict(f['originals'][0]); bad['secured']=bad['secured'][:-2]+'AA'
try: original(bad,f['now'])
except Exception: pass
else: raise AssertionError('tampered signature accepted')
c=json.loads((base/'checkpoint.json').read_text()); vc=original(c['credential'],c['now']); d=definition(c['schema'],c['now'])
assert validate(d,vc)
for k in ('provesNoFork','provesLatest','provesPersonhood','provesResidency'): assert vc['credentialSubject']['claims'][k] is False
print('Portable evidence: 8 signed originals, definition digests, independent semantics and immutable selection metadata verified; provider finality not asserted')
# Verify the operator's detached evidence/export claim independently of Node.
f=json.loads((base/'payment-export.json').read_text()); b=f['bundle']; a=f['authority']
verify_history(a['document'],a['did'])
h,p,s=b['signedManifest'].split('.'); header=decode(h)
assert header['alg']=='ML-DSA-65' and header['typ']=='sitla-export+jws'
k=next(k for k in a['authorization']['payload']['keys'] if k['id']==header['kid'] and k['role']=='assertion')
from verify_complete_vc_pqc import b64
from dilithium_py.ml_dsa import ML_DSA_65
assert ML_DSA_65.verify(b64(k['public_key']),(h+'.'+p).encode(),b64(s))
assert b['manifest']['subjectDid'].startswith('did:') and 'account' not in b['manifest']
assert decode(p)==b['manifest'] and b['manifest']['operator']==a['did']
for r in b['records']:
    original(dict(secured=r['secured'],authority=a),f['now'])
    assert next(x['digest'] for x in b['manifest']['records'] if x['id']==r['id'])==sha(canonical(r))
for item in b['attachments']:
    assert next(x['digest'] for x in b['manifest']['attachments'] if x['kind']==item['kind'] and x['reference']==item['reference'])==sha(canonical(item))
assert b['manifest']['schemaDigest']==sha(canonical(b['schema']))
assert b['manifest']['keyMaterialDigest']==sha(canonical(b['keyMaterial']))
print('Signed operator payment/export manifest and original hashes verified; not provider-signed settlement.')
