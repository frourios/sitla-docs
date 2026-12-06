# SPDX-License-Identifier: Apache-2.0
"""One reproducible synthetic measurement, not a benchmark-based guarantee."""
import hashlib
import importlib.util
import json
from pathlib import Path
import platform
import random
import time

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('rank', ROOT / 'reference/did_pagerank.py')
rank = importlib.util.module_from_spec(spec)
spec.loader.exec_module(rank)
rng = random.Random(20)
vertices = [f'did:example:n{i:04}' for i in range(300)]
graph = {'profile': rank.BASE, 'vertices': vertices, 'candidates': vertices,
         'anchors': {v: [1, 5] for v in vertices[:5]}, 'references': [],
         'evaluations': [], 'penalties': [],
         'parameters': {'alpha': [1, 2], 'lambda': [1, 1], 'K': [100, 1],
                        'iterations': 64, 'quantum': [1, 1000000000]}}
for v in vertices:
    others = [w for w in vertices if w != v]
    graph['references'] += [[v, w] for w in rng.sample(others, rng.randint(1, 7))]
    graph['evaluations'].append([v, rng.choice(others), rng.choice([-1, 1])])
encoded = json.dumps(graph, sort_keys=True, separators=(',', ':'), ensure_ascii=False).encode()
start = time.perf_counter()
result = rank.calculate(graph)
elapsed = time.perf_counter() - start
fractions = list(result['influence'].values())
for row in result['rows']:
    fractions.extend(row['exact'].values())
fractions.extend(v for v in result['diagnostics'].values() if v is not None)
print(json.dumps({'scope': 'One unsigned synthetic arithmetic run; no VC/provider verification',
                  'seed': 20, 'vertices': len(vertices), 'references': len(graph['references']),
                  'evaluations': len(graph['evaluations']), 'iterations': 64,
                  'inputSha3_512': hashlib.sha3_512(encoded).hexdigest(),
                  'calculatorSha3_512': hashlib.sha3_512((ROOT / 'reference/did_pagerank.py').read_bytes()).hexdigest(),
                  'benchmarkScriptSha3_512': hashlib.sha3_512(Path(__file__).read_bytes()).hexdigest(),
                  'python': platform.python_version(), 'implementation': platform.python_implementation(),
                  'architecture': platform.machine(), 'elapsedSeconds': elapsed,
                  'maxPublishedFractionBits': max(abs(int(x)).bit_length() for pair in fractions for x in pair)},
                 indent=2))
