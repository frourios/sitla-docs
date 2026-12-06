# SPDX-License-Identifier: Apache-2.0
"""Independent interpreter checks against the same data consumed by Worker tests."""
import json
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'reference'))
from schema_semantics import prepare, validate
f=json.loads((Path(__file__).resolve().parents[1]/'artifacts/schema-semantics-v2/vectors.json').read_text())
for c in f['cases']:
    assert validate(c['schema'],c['instance']) == c['valid'], c['id']
for c in f['invalidSchemas']:
    try: prepare(c['schema'])
    except (ValueError,TypeError): pass
    else: raise AssertionError(c['id'])
print(f"Schema semantics: {len(f['cases'])} instances, {len(f['invalidSchemas'])} rejected definitions")
