// SPDX-License-Identifier: Apache-2.0
import test from "node:test";
import assert from "node:assert/strict";
import { readFile } from "node:fs/promises";
import { createHash } from "node:crypto";
import { verifyCompleteCredential } from "../reference/credential-jwt-pqc.ts";
import { verifyHistory, historyRoot, historyDigest } from "../reference/did-history-v3.ts";
import { canonical } from "../reference/codec.ts";
const load=async(name:string)=>JSON.parse(await readFile(new URL(`../artifacts/historical/portable-state-v1/${name}.json`,import.meta.url),"utf8"));
const hash=(s:string)=>createHash("sha3-512").update(s).digest("hex");
async function original(item:any,now:number){
 const h=JSON.parse(Buffer.from(item.secured.split('.')[0],"base64url").toString()), a=item.authority;
 const document=a.document??{...historyRoot(a.descriptor),licenses:["CC0-1.0"],history:{profile:"sitla-did-history/3",coverage:"subset",rootDescriptor:a.descriptor,rootTransitions:[],keyHistories:[{rootDescriptor:a.descriptor,series:a.authorization.payload.authorization_series_id,records:[a.authorization],headDigest:historyDigest(a.authorization)}]}};
 const did=document.id;verifyHistory(document,did);
 const grant=a.authorization, key=grant.payload.keys.find((k:any)=>k.id===h.kid&&k.role==="assertion");
 assert.ok(key);assert.ok(document.history.keyHistories.some((s:any)=>s.records.some((g:any)=>canonical(g)===canonical(grant))));
 const checked=await verifyCompleteCredential(item.secured,{kty:"AKP",alg:"ML-DSA-65",pub:key.public_key,kid:key.id},now);
 assert.equal(checked.vc.issuer,did);
 if(item.contentHash)assert.equal(hash(item.secured),item.contentHash);
 return checked.vc;
}
function definition(vc:any,ref:any){
 const bytes=canonical(vc.credentialSubject.jsonSchema);
 assert.equal(ref.id,"urn:sitla:schema:sha3-512:"+hash(bytes));
 assert.equal(ref.type,"JsonSchema");
 assert.equal(ref.digestSRI,"sha384-"+createHash("sha384").update(bytes).digest("base64"));
}
test("public signed portable schemas and adopted/reissued work originals",async()=>{
 const f=await load("work-evidence");
 assert.equal(f.lock.semanticsProfile,"sitla-json-schema/2");assert.equal(f.lock.engineProfile,undefined);
 for(const s of f.schemas)definition(await original(s,f.now),s.reference);
 assert.notEqual(f.schemas[0].reference.id,f.schemas[1].reference.id);
 for(const item of f.originals){const vc=await original(item,f.now);const s=f.schemas[item.version==="adopted"?0:1];assert.deepEqual(vc.credentialSchema,s.reference);}
 for(const a of f.adopted){const old=f.originals.find((o:any)=>o.role===a.role&&o.version==="adopted"), fresh=f.originals.find((o:any)=>o.role===a.role&&o.version==="reissued");assert.equal(a.contentHash,old.contentHash);assert.notEqual(old.contentHash,fresh.contentHash);}
 const tampered={...f.originals[0],secured:f.originals[0].secured.slice(0,-2)+"AA"};await assert.rejects(()=>original(tampered,f.now));
});
test("public self-issued checkpoint signature and explicit limited claims",async()=>{
 const f=await load("checkpoint"),vc=await original(f.credential,f.now);definition(await original(f.schema,f.now),f.schema.reference);assert.deepEqual(vc.credentialSchema,f.schema.reference);
 for(const key of ["provesNoFork","provesLatest","provesPersonhood","provesResidency"])assert.equal(vc.credentialSubject.claims[key],false);
});
