// SPDX-License-Identifier: Apache-2.0
import assert from "node:assert/strict";
import {readFile} from "node:fs/promises";
import {createPublicKey} from "node:crypto";
import {test} from "node:test";
import {Ajv2020} from "ajv/dist/2020.js";
import {validateLifecycleReceipt,lifecycleSignatureValid} from "../reference/lifecycle-did.ts";
const base=new URL('../artifacts/lifecycle-v3/',import.meta.url);
const f=JSON.parse(await readFile(new URL('signed-receipts.json',base),'utf8'));
const ajv=new Ajv2020({strict:false});
const request=ajv.compile(JSON.parse(await readFile(new URL('request.schema.json',base),'utf8')));
const signed=ajv.compile(JSON.parse(await readFile(new URL('signed-receipt.schema.json',base),'utf8')));
test('DID lifecycle/3 authenticates real signed receipts and exact subject bindings',()=>{
 assert.equal(f.records.length,4);
 for(const r of f.records){
  assert.ok(request(r.request),JSON.stringify(request.errors));assert.ok(signed(r.receipt),JSON.stringify(signed.errors));
  validateLifecycleReceipt(r.request,r.receipt.payload);
  const k=f.keys.find((k:any)=>k.kid===r.receipt.signature.key_id);assert.ok(k);
  assert.ok(lifecycleSignatureValid(r.receipt,k.kid,createPublicKey({key:k,format:'jwk'})));
  assert.equal(r.request.profile,'sitla-identity-lifecycle/3');assert.match(r.request.subject_did,/^did:sitla:v3:/);
  assert.equal(Object.hasOwn(r.request,'account_id'),false);
  assert.equal(r.request.purpose,'registration-lifecycle');
  assert.equal(Object.hasOwn(r.receipt.payload,'account_state'),false);
  assert.equal(typeof r.receipt.payload.registration_state,'string');
  assert.equal(request({...r.request,purpose:'account-lifecycle'}),false);
  if(r.request.operation==='delete-registration')assert.equal(request({...r.request,operation:'delete-account'}),false);
  const oldState=structuredClone(r.receipt);oldState.payload.account_state=oldState.payload.registration_state;delete oldState.payload.registration_state;
  assert.equal(signed(oldState),false);

  const alias={...r.request,subject_did:'https://operator.example/accounts/'+'A'.repeat(22)};
  assert.equal(request(alias),false);
  assert.throws(()=>validateLifecycleReceipt({...r.request,subject_did:'did:sitla:v3:'+'A'.repeat(86)},r.receipt.payload));
  const changed=structuredClone(r.receipt);changed.payload.subject_did='did:sitla:v3:'+'B'.repeat(86);
  assert.equal(lifecycleSignatureValid(changed,k.kid,createPublicKey({key:k,format:'jwk'})),false);
 }
});
