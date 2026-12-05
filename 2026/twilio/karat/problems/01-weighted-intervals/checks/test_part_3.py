import unittest

from service import run


class Part3Checks(unittest.TestCase):
    def test_rank_separately_and_break_ties_by_id(self):
        request = {'sessions': [{'tenant': 'b',
                       'start': 0,
                       'end': 10,
                       'tier': 'standard',
                       'units': 3},
                      {'tenant': 'a',
                       'start': 0,
                       'end': 10,
                       'tier': 'standard',
                       'units': 3},
                      {'tenant': 'c',
                       'start': 0,
                       'end': 2,
                       'tier': 'premium',
                       'units': 8},
                      {'tenant': 'quiet',
                       'start': 0,
                       'end': 2,
                       'tier': 'standard',
                       'units': 1}],
         'capacities': {'standard': 1, 'premium': 4},
         'topK': 1}
        expected = {'tenants': {'a': {'peak': 3, 'breachSeconds': 10, 'excessUnitSeconds': 20},
                     'b': {'peak': 3, 'breachSeconds': 10, 'excessUnitSeconds': 20},
                     'c': {'peak': 8, 'breachSeconds': 2, 'excessUnitSeconds': 8},
                     'quiet': {'peak': 1,
                               'breachSeconds': 0,
                               'excessUnitSeconds': 0}},
         'ranking': {'premium': ['c'], 'standard': ['a']}}
        self.assertEqual(expected, run(request))

    def test_empty_ranking_remains_explicit(self):
        request = {'sessions': [], 'capacities': {'standard': 2}, 'topK': 0}
        expected = {'tenants': {}, 'ranking': {'standard': []}}
        self.assertEqual(expected, run(request))
