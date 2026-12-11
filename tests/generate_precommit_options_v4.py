# SPDX-License-Identifier: Apache-2.0
# Additional public fixture family; never rewrite existing signed history vectors.
import base64, copy, json
from dilithium_py.ml_dsa import ML_DSA_65
from verify_did_history_v4 import BASE, did, root, digest, encoded, verify
enc=lambda b:base64.urlsafe_b64encode(b).decode().rstrip('=')
keys=[ML_DSA_65.keygen() for _ in range(3)]
def descriptor(i):return {'version':3,'identitySuite':'ML-DSA-65','identityPublicKey':enc(keys[i][0])}
B,C=descriptor(1),descriptor(2)
future={'version':4,'identitySuite':'UNSUPPORTED-FUTURE','identityPublicKey':enc(keys[2][0])}
A={**descriptor(0),'nextRootCommitments':[digest(B),digest(C),digest(future)]}
def sign(i,p,context):return enc(ML_DSA_65.sign(keys[i][1],encoded(p),ctx=context.encode(),deterministic=True))
def document(j,successor):
    p={'protocol':'sitla-key-history/4','type':'OperationalKeyAuthorization','operation':'replace-operational-keys','role':'identity-root','root':did(successor),'operational_did':did(successor),'keys':[{'id':did(successor)+'#assertion','suite':'ML-DSA-65','public_key':enc(keys[j][0]),'role':'assertion'}],'audience':did(A),'purpose':'root-continuity','authorization_series_id':'continuity','sequence':0,'predecessor_digest':None,'issued_at':'2026-11-29T00:00:00Z','expires_at':'2030-01-01T00:00:00Z','status_reference':'https://operator.example/status','request_id':'alternative-successor'}
    g={'payload':p,'signature':{'suite':'ML-DSA-65','context':'SITLA/root/4','value':sign(j,p,'SITLA/root/4')}}
    t={'protocol':'sitla-did-history/4','type':'DIDRootTransition','predecessor':did(A),'successor':did(successor),'predecessorDescriptor':A,'successorDescriptor':successor,'previousTransitionDigest':None,'successorAuthorizationDigest':digest(g),'issuedAt':'2026-11-29T00:00:00Z','purpose':'root-continuity'}
    return {**root(successor),'licenses':['CC0-1.0'],'history':{'profile':'sitla-did-history/4','coverage':'subset','rootDescriptor':successor,'keyHistories':[{'rootDescriptor':successor,'series':'continuity','records':[g],'headDigest':digest(g)}],'rootTransitions':[{'payload':t,'predecessorSignature':sign(0,t,'SITLA/continuity/4'),'successorSignature':sign(j,t,'SITLA/continuity/4')}]}}
positive=[]
for name,index,successor in [('first-option',1,B),('second-option',2,C)]:
    d=document(index,successor);positive.append({'id':name,'document':d,'expectedDid':d['id'],'result':verify(d,d['id'])})
negative=[]
for name,values in [('empty',[]),('duplicates',[digest(B),digest(B)]),('too-many',[digest(B),digest(C),digest(future),'f'*128]),('malformed',['bad'])]:
    d=copy.deepcopy(positive[0]['document']);d['history']['rootTransitions'][0]['payload']['predecessorDescriptor']['nextRootCommitments']=values;negative.append({'id':name,'document':d,'expectedDid':d['id']})
d=copy.deepcopy(positive[0]['document']);d['history']['rootTransitions'][0]['payload']['predecessorDescriptor']['nextRootCommitment']=digest(B);negative.append({'id':'both-forms','document':d,'expectedDid':d['id']})
d=copy.deepcopy(positive[0]['document']);d['history']['rootTransitions'][0]['payload']['successorDescriptor']=future;negative.append({'id':'unsupported-suite-even-if-committed','document':d,'expectedDid':d['id']})
d=copy.deepcopy(positive[0]['document']);d['history']['rootTransitions'][0]['payload']['predecessorDescriptor']['nextRootCommitments']=['f'*128];negative.append({'id':'uncommitted-successor','document':d,'expectedDid':d['id']})
(BASE/'precommit-options.json').write_text(json.dumps({'profile':'sitla-did-history/4','positive':positive,'negative':negative},indent=2)+'\n')
print('Wrote alternative-commitment fixtures with disposable keys only.')
