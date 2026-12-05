import unittest

from service import run


class Part2Checks(unittest.TestCase):
    def test_a_breach_ends_when_a_touching_session_starts(self):
        request = {'sessions': [{'tenant': 'atlas',
                       'start': 10,
                       'end': 20,
                       'tier': 'standard',
                       'units': 8},
                      {'tenant': 'atlas',
                       'start': 20,
                       'end': 30,
                       'tier': 'standard',
                       'units': 5}],
         'capacities': {'standard': 5}}
        expected = {'tenants': {'atlas': {'peak': 8,
                               'breachSeconds': 10,
                               'excessUnitSeconds': 30}}}
        self.assertEqual(expected, run(request))

    def test_score_each_change_in_active_load(self):
        request = {'sessions': [{'tenant': 'a',
                       'start': 0,
                       'end': 8,
                       'tier': 'standard',
                       'units': 3},
                      {'tenant': 'a',
                       'start': 2,
                       'end': 6,
                       'tier': 'standard',
                       'units': 4}],
         'capacities': {'standard': 4}}
        expected = {'tenants': {'a': {'peak': 7, 'breachSeconds': 4, 'excessUnitSeconds': 12}}}
        self.assertEqual(expected, run(request))

    def test_large_timestamp_gap(self):
        request = {'sessions': [{'tenant': 'a',
                       'start': 0,
                       'end': 1,
                       'tier': 'standard',
                       'units': 1},
                      {'tenant': 'a',
                       'start': 100000,
                       'end': 100001,
                       'tier': 'standard',
                       'units': 1}],
         'capacities': {'standard': 1}}
        expected = {'tenants': {'a': {'peak': 1, 'breachSeconds': 0, 'excessUnitSeconds': 0}}}
        self.assertEqual(expected, run(request))
