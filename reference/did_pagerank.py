# SPDX-License-Identifier: Apache-2.0
"""Exact, bounded arithmetic on an already-admitted graph, NOT a VC verifier."""
from collections import deque
from fractions import Fraction as Q
import json
import sys

BASE = 'sitla-did-pagerank-reference/1'
CAPPED = 'sitla-did-pagerank-capped/1'
MAX_BYTES, MAX_VERTICES, MAX_EDGES = 2_000_000, 1000, 20000
MAX_ITERATIONS, MAX_BITS, MAX_WORK = 256, 4096, 5_000_000


def require(ok, message):
    if not ok:
        raise ValueError(message)


def rational(value):
    require(isinstance(value, list) and len(value) == 2, 'rational_pair_required')
    require(all(type(x) is int and x.bit_length() <= MAX_BITS for x in value), 'invalid_integer')
    require(value[1] > 0, 'positive_denominator_required')
    return Q(*value)


def bounded(value):
    require(max(value.numerator.bit_length(), value.denominator.bit_length()) <= MAX_BITS,
            'rational_resource_limit')
    return value


def exact(value):
    return [str(value.numerator), str(value.denominator)]


def calculate(graph):
    required = {'profile', 'vertices', 'candidates', 'anchors', 'references',
                'evaluations', 'penalties', 'parameters'}
    require(type(graph) is dict and set(graph) == required, 'invalid_graph_fields')
    require(graph['profile'] in (BASE, CAPPED), 'unsupported_profile')
    vertices = graph['vertices']
    require(type(vertices) is list and 0 < len(vertices) <= MAX_VERTICES, 'vertex_limit')
    require(all(type(v) is str and v.startswith('did:') and len(v.encode()) <= 2048
                for v in vertices), 'invalid_vertex')
    require(len(set(vertices)) == len(vertices), 'duplicate_vertex')
    vertices = sorted(vertices, key=lambda v: v.encode('utf-8'))
    known = set(vertices)
    candidates = graph['candidates']
    require(type(candidates) is list and all(type(v) is str and v in known for v in candidates),
            'unknown_candidate')
    require(len(set(candidates)) == len(candidates), 'duplicate_candidate')
    p = graph['parameters']
    fields = {'alpha', 'lambda', 'K', 'iterations', 'quantum'}
    if graph['profile'] == CAPPED:
        fields.add('cap')
    require(type(p) is dict and set(p) == fields, 'invalid_parameters')
    alpha, negative, scale, delta = (rational(p[k]) for k in ('alpha', 'lambda', 'K', 'quantum'))
    k = p['iterations']
    require(0 <= alpha < 1 and negative >= 0 and scale > 0 and delta > 0, 'invalid_parameter_range')
    require(type(k) is int and 1 <= k <= MAX_ITERATIONS, 'iteration_limit')
    cap = rational(p['cap']) if graph['profile'] == CAPPED else None
    require(cap is None or 0 < cap <= 1, 'invalid_cap')
    require(type(graph['anchors']) is dict and set(graph['anchors']) <= known, 'unknown_anchor')
    b = {v: rational(graph['anchors'][v]) if v in graph['anchors'] else Q(0) for v in vertices}
    require(all(x >= 0 for x in b.values()) and sum(b.values()) == 1, 'invalid_anchor_budget')
    refs, signs = {v: set() for v in vertices}, {}
    for name, width in [('references', 2), ('evaluations', 3)]:
        edges = graph[name]
        require(type(edges) is list and len(edges) <= MAX_EDGES, 'edge_limit')
        for edge in edges:
            require(type(edge) is list and len(edge) == width, 'invalid_edge')
            i, j = edge[:2]
            require(type(i) is str and type(j) is str and i in known and j in known, 'unknown_vertex')
            if name == 'evaluations':
                require(type(edge[2]) is int and edge[2] in (-1, 1), 'invalid_sign')
            if i == j:
                continue
            if name == 'references':
                refs[i].add(j)
            else:
                signs.setdefault((i, j), set()).add(edge[2])
    require(k * (len(vertices) + sum(map(len, refs.values())) + len(signs)) <= MAX_WORK,
            'work_resource_limit')
    evaluations = {v: [] for v in vertices}
    conflicts = []
    for (i, j), values in sorted(signs.items()):
        if len(values) == 1:
            evaluations[i].append((j, next(iter(values))))
        else:
            conflicts.append([i, j])
    deductions, seen = {v: Q(0) for v in vertices}, {}
    require(type(graph['penalties']) is list and len(graph['penalties']) <= MAX_EDGES, 'penalty_limit')
    for penalty in graph['penalties']:
        require(type(penalty) is dict and set(penalty) == {'id', 'target', 'amount'}, 'invalid_penalty')
        ident, target, amount = penalty['id'], penalty['target'], rational(penalty['amount'])
        require(type(ident) is str and 0 < len(ident) <= 2048 and type(target) is str
                and target in known and amount >= 0, 'invalid_penalty')
        if ident in seen:
            require(seen[ident] == (target, amount), 'conflicting_penalty')
        else:
            seen[ident] = (target, amount)
            deductions[target] = bounded(deductions[target] + amount)
    a = {v: Q(0) for v in vertices}
    for _ in range(k):
        following = {v: bounded((1 - alpha) * b[v]) for v in vertices}
        for i in vertices:
            if refs[i]:
                mass = bounded(alpha * a[i] / len(refs[i]))
                for j in sorted(refs[i]):
                    following[j] = bounded(following[j] + mass)
        a = {v: min(following[v], cap) if cap is not None else following[v] for v in vertices}
    positive, minus = {v: Q(0) for v in vertices}, {v: Q(0) for v in vertices}
    for i in vertices:
        if evaluations[i]:
            mass = bounded(a[i] / len(evaluations[i]))
            for j, sign in evaluations[i]:
                totals = positive if sign == 1 else minus
                totals[j] = bounded(totals[j] + mass)
    distance = {v: None for v in vertices}
    queue = deque(v for v in vertices if b[v] > 0)
    for v in queue:
        distance[v] = 0
    while queue:
        i = queue.popleft()
        for j in sorted(refs[i]):
            if distance[j] is None:
                distance[j] = distance[i] + 1
                queue.append(j)
    rows = []
    for v in candidates:
        values = {'P': positive[v], 'N': minus[v], 'C': bounded(positive[v] + minus[v]),
                  'D': deductions[v], 'S': bounded(scale * bounded(positive[v] - negative * minus[v])
                                                - deductions[v])}
        rows.append({'did': v, 'ticks': {f: str(int(bounded(x / delta))) for f, x in values.items()},
                     'exact': {f: exact(x) for f, x in values.items()}, 'anchorDistance': distance[v]})
    rows.sort(key=lambda row: (-int(row['ticks']['S']), row['did'].encode('utf-8')))
    for row in rows:
        row['competitionRank'] = 1 + sum(int(other['ticks']['S']) > int(row['ticks']['S']) for other in rows)
    total = bounded(sum(a.values()))
    shares = [bounded(x / total) for x in a.values()] if total else []
    concentration = bounded(sum(bounded(x * x) for x in shares))
    return {'profile': graph['profile'], 'influence': {v: exact(a[v]) for v in vertices},
            'influenceTicks': {v: str(int(bounded(a[v] / delta))) for v in vertices},
            'rows': rows, 'conflicts': conflicts,
            'diagnostics': {'totalInfluence': exact(total),
                            'maxInfluence': exact(max(a.values())),
                            'effectiveEvaluatorDIDs': exact(bounded(1 / concentration)) if concentration else None}}


def load(data):
    require(len(data) <= MAX_BYTES, 'input_byte_limit')
    def pairs(items):
        result = {}
        for key, value in items:
            require(key not in result, 'duplicate_json_key')
            result[key] = value
        return result
    return json.loads(data.decode('utf-8'), object_pairs_hook=pairs,
                      parse_float=lambda _: require(False, 'float_not_supported'),
                      parse_constant=lambda _: require(False, 'nonfinite_not_supported'))


if __name__ == '__main__':
    try:
        print(json.dumps(calculate(load(sys.stdin.buffer.read(MAX_BYTES + 1))),
                         sort_keys=True, separators=(',', ':')))
    except (ValueError, TypeError, RecursionError) as error:
        print(str(error), file=sys.stderr)
        sys.exit(1)
