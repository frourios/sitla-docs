# SPDX-License-Identifier: Apache-2.0
"""Independent bounded interpreter for sitla-json-schema/2. No network or JS engine."""
import json
import re
from urllib.parse import unquote

DRAFT = 'https://json-schema.org/draft/2020-12/schema'
SINGLE = {'items', 'contains', 'additionalProperties', 'propertyNames', 'not', 'if', 'then', 'else'}
ARRAYS = {'prefixItems', 'allOf', 'anyOf', 'oneOf'}
MAPS = {'$defs', 'properties', 'dependentSchemas'}
ANNOTATIONS = {'$comment', 'title', 'description', 'lang', 'dir', 'default', 'examples', 'deprecated', 'readOnly', 'writeOnly', 'format'}
COUNTS = {'minProperties', 'maxProperties', 'minItems', 'maxItems', 'minContains', 'maxContains', 'minLength', 'maxLength'}
BOUNDS = {'minimum', 'maximum', 'exclusiveMinimum', 'exclusiveMaximum', 'multipleOf'}
KEYS = SINGLE | ARRAYS | MAPS | ANNOTATIONS | COUNTS | BOUNDS | {'$id', '$schema', '$ref', 'type', 'const', 'enum', 'required', 'dependentRequired', 'uniqueItems'}
TYPES = {'null', 'boolean', 'object', 'array', 'number', 'integer', 'string'}


def canonical(value, depth=0):
    if depth > 32:
        raise ValueError('resource_limit')
    if value is None or type(value) is bool:
        return json.dumps(value)
    if type(value) is str:
        value.encode('utf-8')
        return json.dumps(value, ensure_ascii=False)
    if type(value) is int and abs(value) <= 9007199254740991:
        return str(value)
    if type(value) is list:
        return '[' + ','.join(canonical(v, depth+1) for v in value) + ']'
    if type(value) is dict:
        return '{' + ','.join(canonical(k) + ':' + canonical(value[k], depth+1) for k in sorted(value, key=lambda s: s.encode('utf-16-be'))) + '}'
    raise ValueError('noncanonical_value')


def prepare(schema):
    if len(canonical(schema).encode()) > 16384:
        raise ValueError('schema_bytes')
    if type(schema) is not dict or schema.get('$schema') != DRAFT:
        raise ValueError('schema_dialect')
    nodes, edges = {}, {}
    def walk(node, path, depth):
        if depth > 16 or len(nodes) >= 128:
            raise ValueError('schema_resource_limit')
        if type(node) is not bool and (type(node) is not dict or not set(node) <= KEYS):
            raise ValueError('schema_keyword')
        nodes[path], edges[path] = node, []
        if type(node) is bool:
            return
        if path and ('$id' in node or '$schema' in node):
            raise ValueError('nested_resource')
        for k in COUNTS | BOUNDS:
            if k in node and (type(node[k]) is not int or k in COUNTS and node[k] < 0 or k == 'multipleOf' and node[k] <= 0):
                raise ValueError('schema_number')
        if 'type' in node:
            values = node['type'] if type(node['type']) is list else [node['type']]
            if not values or any(type(v) is not str or v not in TYPES for v in values) or len(set(values)) != len(values):
                raise ValueError('schema_type')
        for k in ('required',):
            if k in node and (type(node[k]) is not list or any(type(x) is not str for x in node[k]) or len(set(node[k])) != len(node[k])):
                raise ValueError('schema_required')
        if 'enum' in node and (type(node['enum']) is not list or not node['enum'] or len({canonical(v) for v in node['enum']}) != len(node['enum'])):
            raise ValueError('schema_enum')
        for k in ANNOTATIONS:
            if k not in node:
                continue
            if k in {'$comment','title','description','lang','format'} and type(node[k]) is not str:
                raise ValueError('schema_annotation')
            if k in {'deprecated','readOnly','writeOnly'} and type(node[k]) is not bool:
                raise ValueError('schema_annotation')
            if k == 'examples' and type(node[k]) is not list or k == 'dir' and node[k] not in ('ltr','rtl','auto'):
                raise ValueError('schema_annotation')
        if 'dependentRequired' in node:
            if type(node['dependentRequired']) is not dict:
                raise ValueError('schema_dependency')
            for v in node['dependentRequired'].values():
                if type(v) is not list or any(type(x) is not str for x in v) or len(set(v)) != len(v):
                    raise ValueError('schema_dependency')
        if 'uniqueItems' in node and type(node['uniqueItems']) is not bool:
            raise ValueError('schema_unique')
        for k in ('$id', '$ref'):
            if k in node and type(node[k]) is not str:
                raise ValueError('schema_reference')
        if '$id' in node and (not re.fullmatch(r"[A-Za-z][A-Za-z0-9+.-]*:[A-Za-z0-9._~:/?@!$&'()*+,;=%\[\]\-]+", node['$id']) or re.search(r'%(?![A-Fa-f0-9]{2})',node['$id'])):
            raise ValueError('schema_resource_id')
        def child(v, suffix):
            target = path + '/' + suffix
            edges[path].append(target)
            walk(v, target, depth+1)
        for k in sorted(SINGLE):
            if k in node:
                child(node[k], k)
        for k in sorted(ARRAYS):
            if k in node:
                if type(node[k]) is not list or not node[k]:
                    raise ValueError('schema_array')
                for i, v in enumerate(node[k]):
                    child(v, k + '/' + str(i))
        for k in sorted(MAPS):
            if k in node:
                if type(node[k]) is not dict:
                    raise ValueError('schema_map')
                for name, value in node[k].items():
                    child(value, k + '/' + name.replace('~', '~0').replace('/', '~1'))
    walk(schema, '', 0)
    for path, node in nodes.items():
        if type(node) is dict and '$ref' in node:
            if not node['$ref'].startswith('#'):
                raise ValueError('remote_reference')
            if re.search(r'%(?![A-Fa-f0-9]{2})', node['$ref']): raise ValueError('malformed_escape')
            target = unquote(node['$ref'][1:], errors='strict')
            if target not in nodes:
                raise ValueError('unknown_reference')
            edges[path].append(target)
    active, done = set(), set()
    def visit(path):
        if path in active:
            raise ValueError('schema_cycle')
        if path in done:
            return
        active.add(path)
        for target in edges[path]:
            visit(target)
        active.remove(path)
        done.add(path)
    visit('')
    return schema


def validate(schema, instance, work=1000000):
    prepare(schema)
    try:
        if len(canonical(instance).encode()) > 524288:
            return False
    except ValueError:
        return False
    remaining = [work]
    def step():
        remaining[0] -= 1
        if remaining[0] < 0:
            raise ValueError('credential_schema_resource_limit')
    def equal(a, b):
        step()
        if type(a) is not type(b):
            return False
        if type(a) is list:
            return len(a) == len(b) and all(equal(x,y) for x,y in zip(a,b))
        if type(a) is dict:
            return set(a) == set(b) and all(equal(a[k], b[k]) for k in sorted(a))
        return a == b
    def evaluate(s, v):
        step()
        if type(s) is bool:
            return s
        names = {type(None):'null', bool:'boolean', dict:'object', list:'array', int:'integer', str:'string'}
        typ = names.get(type(v))
        if 'type' in s:
            types = s['type'] if type(s['type']) is list else [s['type']]
            if typ not in types and not (typ == 'integer' and 'number' in types):
                return False
        if 'const' in s and not equal(s['const'],v) or 'enum' in s and not any(equal(e,v) for e in s['enum']):
            return False
        if '$ref' in s:
            target = schema
            path = unquote(s['$ref'][1:], errors='strict')
            if path:
                for key in path[1:].split('/'):
                    target = target[key.replace('~1','/').replace('~0','~')]
            if not evaluate(target,v):
                return False
        if 'allOf' in s and not all(evaluate(x,v) for x in s['allOf']): return False
        if 'anyOf' in s and not any(evaluate(x,v) for x in s['anyOf']): return False
        if 'oneOf' in s and sum(evaluate(x,v) for x in s['oneOf']) != 1: return False
        if 'not' in s and evaluate(s['not'],v): return False
        if 'if' in s:
            key = 'then' if evaluate(s['if'],v) else 'else'
            if key in s and not evaluate(s[key],v): return False
        if typ == 'integer':
            if 'minimum' in s and v < s['minimum'] or 'maximum' in s and v > s['maximum']: return False
            if 'exclusiveMinimum' in s and v <= s['exclusiveMinimum'] or 'exclusiveMaximum' in s and v >= s['exclusiveMaximum']: return False
            if 'multipleOf' in s and v % s['multipleOf']: return False
        if typ == 'string':
            if 'minLength' in s and len(v) < s['minLength'] or 'maxLength' in s and len(v) > s['maxLength']: return False
        if typ == 'array':
            if 'minItems' in s and len(v) < s['minItems'] or 'maxItems' in s and len(v) > s['maxItems']: return False
            prefix = s.get('prefixItems', [])
            for i, item in enumerate(v):
                sub = prefix[i] if i < len(prefix) else s.get('items')
                if sub is not None and not evaluate(sub,item): return False
            if s.get('uniqueItems') and any(equal(v[i],v[j]) for i in range(len(v)) for j in range(i)): return False
            if 'contains' in s:
                count = sum(evaluate(s['contains'],x) for x in v)
                if count < s.get('minContains',1) or count > s.get('maxContains',len(v)): return False
        if typ == 'object':
            if 'minProperties' in s and len(v) < s['minProperties'] or 'maxProperties' in s and len(v) > s['maxProperties']: return False
            if not set(s.get('required',[])) <= set(v): return False
            for key in sorted(v):
                if 'propertyNames' in s and not evaluate(s['propertyNames'],key): return False
                sub = s.get('properties',{}).get(key,s.get('additionalProperties'))
                if sub is not None and not evaluate(sub,v[key]): return False
                if not set(s.get('dependentRequired',{}).get(key,[])) <= set(v): return False
                if key in s.get('dependentSchemas',{}) and not evaluate(s['dependentSchemas'][key],v): return False
        return True
    return evaluate(schema, instance)
