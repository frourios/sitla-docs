# SPDX-License-Identifier: Apache-2.0
"""Independent verification of synthetic operator-signed DID lifecycle observations."""
import json
from pathlib import Path
from jsonschema import Draft202012Validator
from dilithium_py.ml_dsa import ML_DSA_65
from verify_did_history_v4 import encoded, digest, b64
base=Path(__file__).resolve().parents[1]/'artifacts/lifecycle-v3'
f=json.loads((base/'signed-receipts.json').read_text())
request=Draft202012Validator(json.loads((base/'request.schema.json').read_text()))
receipt=Draft202012Validator(json.loads((base/'signed-receipt.schema.json').read_text()))
assert len(f['records'])==4
for r in f['records']:
    request.validate(r['request']); receipt.validate(r['receipt'])
    p=r['receipt']['payload']; q=r['request']; s=r['receipt']['signature']
    assert 'account_id' not in q and q['subject_did'].startswith('did:sitla:v3:')
    for k in ['operation','operator_id','subject_did','request_id','audience','mandate_id']:assert p[k]==q[k]
    assert q['purpose']=='registration-lifecycle' and 'account_state' not in p and isinstance(p['registration_state'],str)
    assert not request.is_valid({**q,'purpose':'account-lifecycle'})
    assert p['request_digest']==digest(q)
    key=next(k for k in f['keys'] if k['kid']==s['key_id'])
    assert s['suite']=='ML-DSA-65' and ML_DSA_65.verify(b64(key['pub'],1952),encoded(p),b64(s['value'],3309))
    bad={**q,'subject_did':'https://operator.example/accounts/'+'A'*22}
    assert not request.is_valid(bad)
print('DID lifecycle/3: 4 operator-signed receipts, exact DID bindings and retired-alias rejection verified.')
