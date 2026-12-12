<!-- SPDX-License-Identifier: CC0-1.0 -->
# Bounded JSON Schema Semantics

**Revision 0.24. Profiles: `sitla-upload-schema/2`, `sitla-json-schema/2`. Draft.**

## 1. Meaning and admission

This profile defines validation independently of a JavaScript package. Root definitions are objects with `$schema: https://json-schema.org/draft/2020-12/schema`. Root `$id` is optional; it is not required to equal a content hash. Its lexical form is ASCII scheme `[A-Za-z][A-Za-z0-9+.-]*`, colon, then one or more characters from `[A-Za-z0-9._~:/?@!$&'()*+,;=%\[\]\-]`; every percent escape has two hexadecimal digits and fragments are excluded. No scheme-specific fetch or URL-parser normalization occurs. Nested `$id` and `$schema`, network references and cyclic references are rejected. A missing annotation does not change validation. Unknown keywords are rejected, not ignored. This is a bounded subset, not support for every Draft 2020-12 vocabulary.

Definitions use at most 16 KiB of canonical UTF-8, 128 schema nodes and schema nesting depth 16. Values use SITLA canonical JSON: null, booleans, Unicode strings, arrays, objects and integers within ±9007199254740991; fractional, non-finite and negative-zero numbers are outside the domain. Keys are ordered by UTF-16 code units without normalization. No validator inserts defaults, coerces values or mutates an instance. String length counts Unicode code points. Object equality ignores key order, array equality preserves order, and booleans are distinct from numbers.

## 2. Supported assertions

| Keywords | Meaning |
| --- | --- |
| `type` | A supported type or nonempty distinct list: null, boolean, object, array, number, integer, string. Number and integer coincide in this integer-only domain. |
| `const`, `enum` | Structural equality; enum is nonempty and has distinct values. |
| `$defs`, `$ref` | Definitions and acyclic local JSON Pointer fragment references. Pointer escaping follows RFC 6901; siblings of `$ref` also apply. |
| `allOf`, `anyOf`, `oneOf`, `not` | All, at least one, exactly one, or none of the indicated assertions. Arrays are nonempty. |
| `if`, `then`, `else` | Apply the selected branch; an absent selected branch adds no constraint. `then`/`else` without `if` add none. |
| `minimum`, `maximum`, `exclusiveMinimum`, `exclusiveMaximum`, `multipleOf` | Exact integer comparisons and divisibility; multipleOf is positive. Apply only to numbers. |
| `minLength`, `maxLength` | Code point bounds, applied only to strings. |
| `prefixItems`, `items` | Prefix schemas apply at their indexed positions; items applies beyond the prefix. Missing schemas impose no assertion. |
| `minItems`, `maxItems`, `uniqueItems` | Array size and pairwise structural distinctness. |
| `contains`, `minContains`, `maxContains` | Count matching items; default minimum is one. Count constraints without contains have no effect. |
| `properties`, `required`, `additionalProperties` | Own object keys only. Named properties use their schema; other keys use additionalProperties. |
| `propertyNames`, `minProperties`, `maxProperties` | Validate each key as a string and bound own-key count. |
| `dependentRequired`, `dependentSchemas` | An own triggering key requires the named keys or validates the whole object against its dependency schema. |

Boolean subschemas accept/reject all values. Assertions for another instance type have no effect. Count bounds are nonnegative safe integers. Contradictory bounds are valid definitions which may accept nothing. Required/dependency lists contain distinct strings.

`$comment`, `title`, `description`, `lang`, `dir`, `default`, `examples`, `deprecated`, `readOnly`, `writeOnly` and `format` are annotations only. In particular format does not validate a date or URI. `pattern`, `patternProperties`, unevaluated keywords, dynamic references and executable validators are excluded. Procedure-specific structural and authorization checks still run after schema validation.

## 3. Work budget and independent reproduction

The reference Worker limits evaluation work to 1,000,000 evaluation/equality steps. A resource-limit failure is incomplete verification and fails admission; it is not evidence that an instance violates a logical assertion. Verifiers may use a different implementation to reproduce acceptance under the same finite semantics. A library name/version is not a signed contractual requirement. Payment snapshots bind this semantics identifier and the exact definition and wrapper hashes.

The TypeScript interpreter is `src/server/protocol/schema-semantics.ts`; the independent standard-library Python interpreter is `reference/schema_semantics.py`. Shared unsigned vectors in `artifacts/schema-semantics-v2/` exercise assertions and rejection boundaries. They do not replace signature or payment-state verification.

## 4. Breaking profile transition

These are new `/2` admission and payment profiles. `/1` snapshots must not be reinterpreted under `/2`. This zero-user breaking release requires a fresh development database/state or an explicit offline reconciliation of old test purchases; an unsupported persisted profile pauses rather than charging or automatically upgrading. Historical published signature fixtures remain historical fixtures.
