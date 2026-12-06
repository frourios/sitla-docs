# SPDX-License-Identifier: Apache-2.0
"""Check hand-derived vectors and invariants; not an independent VC verifier."""
import copy
import hashlib
from fractions import Fraction as Q
import importlib.util
import json
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('rank', ROOT / 'reference/did_pagerank.py')
rank = importlib.util.module_from_spec(spec)
spec.loader.exec_module(rank)
VECTORS = json.loads((ROOT / 'artifacts/did-pagerank-v1/vectors.json').read_text())


class Arithmetic(unittest.TestCase):
    def test_positive_vectors(self):
        for case in VECTORS['positive']:
            with self.subTest(case=case['id']):
                output = rank.calculate(case['input'])
                rows = {row['did']: row for row in output['rows']}
                for field, expected in case['expected'].items():
                    for did, value in expected.items() if isinstance(expected, dict) else []:
                        actual = (output['influence'][did] if field == 'influence' else
                                  rows[did]['ticks']['S'] if field == 'ticks' else
                                  rows[did]['anchorDistance'] if field == 'distances' else
                                  rows[did]['competitionRank'] if field == 'ranks' else
                                  rows[did]['exact'][{'scores': 'S', 'positive': 'P', 'negative': 'N'}[field]])
                        self.assertEqual(actual, value)
                    if field == 'order':
                        self.assertEqual([r['did'] for r in output['rows']], expected)
                    if field == 'conflicts':
                        self.assertEqual(output['conflicts'], expected)
                changed = copy.deepcopy(case['input'])
                for key in ['vertices', 'candidates', 'references', 'evaluations', 'penalties']:
                    changed[key].reverse()
                self.assertEqual(output, rank.calculate(changed))

    def test_negative_vectors(self):
        for case in VECTORS['negative']:
            with self.subTest(case=case['id']), self.assertRaises(ValueError):
                rank.calculate(case['input'])

    def test_unanchored_component_cannot_create_influence(self):
        graph = copy.deepcopy(VECTORS['positive'][0]['input'])
        graph['vertices'] += ['did:example:X', 'did:example:Y']
        graph['references'] += [['did:example:X', 'did:example:Y'], ['did:example:Y', 'did:example:X']]
        graph['evaluations'] += [['did:example:X', 'did:example:C', -1]]
        output = rank.calculate(graph)
        self.assertEqual(output['influence']['did:example:X'], ['0', '1'])
        self.assertEqual(output['rows'][0]['exact']['S'], ['25', '1'])

    def test_cycle_mass_bound_does_not_depend_on_number_of_helpers(self):
        for helpers in [1, 50]:
            graph = copy.deepcopy(VECTORS['positive'][0]['input'])
            anchor, target, entry = 'did:example:A', 'did:example:Z', 'did:example:X'
            component = [entry] + [f'did:example:Y{i}' for i in range(helpers)]
            graph.update(vertices=[anchor, target] + component, candidates=[target],
                         anchors={anchor: [1, 1]},
                         references=[[anchor, entry]] + [[v, component[(i + 1) % len(component)]]
                                                         for i, v in enumerate(component)],
                         evaluations=[[v, target, 1] for v in component])
            graph['parameters']['iterations'] = 64
            output = rank.calculate(graph)
            mass = sum(Q(*map(int, output['influence'][v])) for v in component)
            # Closed-form recurrence m_k = 1/4 + m_(k-1)/2, starting at m_1=0.
            self.assertEqual(mass, Q(1, 2) - Q(1, 2**64))
            self.assertLess(mass, Q(1, 2))
            self.assertEqual(Q(*map(int, output['rows'][0]['exact']['S'])), 100 * mass)

    def test_cap_and_combined_evaluation_budget(self):
        graph = copy.deepcopy(VECTORS['positive'][0]['input'])
        graph['profile'] = rank.CAPPED
        graph['parameters']['cap'] = [1, 10]
        output = rank.calculate(graph)
        self.assertTrue(all(Q(*map(int, value)) <= Q(1, 10) for value in output['influence'].values()))
        self.assertLessEqual(sum(Q(*map(int, row['exact']['C'])) for row in output['rows']), 1)

    def test_cap_direct_vote_sensitivity_and_disabled_cap(self):
        graph = copy.deepcopy(VECTORS['positive'][0]['input'])
        baseline = rank.calculate(graph)
        graph['profile'] = rank.CAPPED
        graph['parameters']['cap'] = [1, 1]
        self.assertEqual(rank.calculate(graph)['rows'], baseline['rows'])
        graph['parameters']['cap'] = [1, 4]
        before = rank.calculate(graph)
        graph['evaluations'][0][2] = -1
        after = rank.calculate(graph)
        self.assertEqual(before['influence'], after['influence'])
        for left in before['rows']:
            # Match by DID rather than assume that the changed vote preserved order.
            other = next(row for row in after['rows'] if row['did'] == left['did'])
            change = abs(Q(*map(int, left['exact']['S'])) - Q(*map(int, other['exact']['S'])))
            self.assertLessEqual(change, Q(100) * (1 + 1) * Q(1, 4))

    def test_published_example_and_benchmark_provenance(self):
        artifact = ROOT / 'artifacts/did-pagerank-v1'
        self.assertEqual(json.loads((artifact / 'example.json').read_text()), VECTORS['positive'][0]['input'])
        benchmark = json.loads((artifact / 'benchmark.json').read_text())
        for field, file in [('calculatorSha3_512', 'reference/did_pagerank.py'),
                            ('benchmarkScriptSha3_512', 'tests/benchmark_did_pagerank.py')]:
            self.assertEqual(benchmark[field], hashlib.sha3_512((ROOT / file).read_bytes()).hexdigest())

    def test_input_resource_and_json_limits(self):
        for raw in [b'{"profile":1,"profile":2}', b'{"x":NaN}', b'{"x":0.5}', '{}'.encode('utf-16'), b' ' * (rank.MAX_BYTES + 1)]:
            with self.assertRaises(ValueError):
                rank.load(raw)
        graph = copy.deepcopy(VECTORS['positive'][0]['input'])
        graph['parameters']['K'] = [2**(rank.MAX_BITS + 1), 1]
        with self.assertRaises(ValueError):
            rank.calculate(graph)
        graph['vertices'] = [f'did:example:{i}' for i in range(rank.MAX_VERTICES + 1)]
        with self.assertRaisesRegex(ValueError, 'vertex_limit'):
            rank.calculate(graph)
        graph = copy.deepcopy(VECTORS['positive'][0]['input'])
        vs = [f'did:example:w{i}' for i in range(400)]
        graph.update(vertices=vs, candidates=[vs[0]], anchors={vs[0]: [1, 1]},
                     evaluations=[], references=[[v, vs[(i + offset + 1) % len(vs)]]
                                                  for i, v in enumerate(vs) for offset in range(50)])
        graph['parameters']['iterations'] = 256
        with self.assertRaisesRegex(ValueError, 'work_resource_limit'):
            rank.calculate(graph)


if __name__ == '__main__':
    unittest.main(verbosity=2)
