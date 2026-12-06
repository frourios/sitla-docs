<!-- SPDX-License-Identifier: CC0-1.0 -->
# Experimental exact graph arithmetic

This package accompanies [the calculation](../../pages/protocol-did-pagerank.md) and [contest/input guide](../../pages/protocol-did-pagerank-events.md). It is **unsigned arithmetic**, not signed VC, manifest, timestamp, settled-work, provider or event conformance. No payment is executed. Python is the only calculator here; hand-derived expectations and closed-form invariant checks are not an independent second implementation.

- `vectors.json`: 16 hand-derived positive cases and 13 rejection cases. Positive cases cover zero/negative/contested scores, duplicated/self edges, conflicts, deduction deduplication, finite cycle retention, finite-vs-quantized ties, the separate cap and zero alpha. The verifier also checks input reordering, unreachable components, 1/50-helper cycles and parser/resource guards.
- `example.json`: standalone normalized graph for the worked example. Four explicit iterations suffice for its dangling graph; this is not the suggested 64-iteration event preset.
- `benchmark.json`: one local synthetic 300-DID, 64-iteration measurement with exact input/source hashes and Python/architecture metadata. The script is reproducible; elapsed time is host/load-specific, not a published service bound or proof of subsecond computation on other graphs.

From the docs checkout, using Python 3.12+ and only its standard library:

```sh
python3 reference/did_pagerank.py < artifacts/did-pagerank-v1/example.json
python3 tests/verify_did_pagerank.py
python3 tests/benchmark_did_pagerank.py
```

`npm run test:pagerank` and `npm run benchmark:pagerank` are equivalent script entry points (use `vp run` when working through the application's Vite+ toolchain). CI runs the verifier after setting up Python. These files add no dependency or admission bypass to Workers.

## Normalized input contract

Input is one UTF-8 JSON object with exactly `profile`, `vertices`, `candidates`, `anchors`, `references`, `evaluations`, `penalties`, `parameters`. Every vertex is an already-resolved exact DID string; every endpoint/anchor/candidate must be declared. Root resolution, signatures, status, proposition/license checks, issuer-selection manifests, paid evidence and time windows occur **before** this calculator. No calculator result certifies them.

Rationals are two JSON integers `[numerator, positiveDenominator]`; floats, booleans and nonfinite tokens are not numeric substitutes. `parameters` requires `alpha`, `lambda`, `K`, `iterations`, `quantum` without defaults. The baseline `sitla-did-pagerank-reference/1` rejects a `cap` field. The distinct `sitla-did-pagerank-capped/1` requires it and implements coordinatewise clipping during every influence update.

`references` contains `[issuer,target]`; `evaluations` contains `[issuer,target,1|-1]`. Copies collapse, self-edges disappear and contradictory evaluation signs exclude that pair. This format implements the conflict-exclusion mode, not issuer-final-manifest admission. Penalties contain `id`, `target`, rational `amount`; they are assumed pre-authorized, identical repeats collapse and conflicting reuse of an ID fails. It is not an arbitrary-user penalty endpoint.

Output candidate `ticks` contains the normative `P/N/C/D/S` integers as decimal strings. `influenceTicks` quantizes influence using the same quantum. The additional `exact` and `influence` fields retain rational diagnostics as `[numeratorString,denominatorString]`. Only tick comparisons define prize ordering. Competition ranks count all strictly higher score ticks; equal ticks share rank, with ascending exact DID UTF-8 bytes for display. `anchorDistance` is graph reachability distance, not proof of current influence, social proximity or personhood. Concentration diagnostics are exact rationals and never rescale scores. The output is not a new signed-result VC schema.

## Resource and evidence boundaries

CLI input is at most 2,000,000 bytes with duplicate keys/floats/nonfinite values rejected. This implementation supports at most 1,000 declared vertices, 20,000 supplied edges per role, 20,000 penalty records and 256 iterations; its iteration work bound is `k*(vertices + distinctReferenceEdges + evaluationPairs) <= 5,000,000`. Parameters and intermediate/published fractions are bounded to 4,096 bits per integer component. A conforming mathematical input exceeding these implementation bounds is rejected, never processed partially and called complete. Parsing depth also remains bounded by Python's recursion limit. These are implementation limits, not a proof of a wall-clock SLA.

The benchmark uses deterministic `Random(20)`, varying reference degree 1–7 and five equally funded source DIDs. Its input digest is SHA3-512 over UTF-8 JSON with recursively sorted keys, compact separators and unescaped non-ASCII characters. That normalized graph digest is distinct from a raw compact-JWS original hash; source/script hashes cover exact file bytes. Changes in either graph or implementation require a new measurement. The review's earlier timing/bit estimates are not treated as independently verified results of this package.

The artifact JSON and this README are CC0-1.0. Reference and verifier/benchmark code retain Apache-2.0 licensing under the repository scope.
