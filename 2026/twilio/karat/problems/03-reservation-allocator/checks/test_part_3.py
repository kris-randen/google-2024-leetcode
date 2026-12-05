import unittest

from service import run


class Part3Checks(unittest.TestCase):
    def test_reject_only_jobs_with_no_compatible_slot(self):
        request = {'capacities': {'gpu': 1, 'blocked': 0},
         'jobs': [{'id': 'a', 'start': 0, 'end': 4, 'pool': 'gpu'},
                  {'id': 'b', 'start': 1, 'end': 3, 'pool': 'gpu'},
                  {'id': 'c', 'start': 4, 'end': 7, 'pool': 'gpu'},
                  {'id': 'd', 'start': 2, 'end': 8, 'pool': 'blocked'},
                  {'id': 'e', 'start': 2, 'end': 6}]}
        expected = {'assignments': {'a': 'gpu:1', 'c': 'gpu:1', 'e': 'general:1'},
         'rejected': [{'id': 'b', 'reason': 'pool_capacity'},
                      {'id': 'd', 'reason': 'pool_capacity'}]}
        self.assertEqual(expected, run(request))

    def test_empty_input(self):
        request = {'jobs': [], 'capacities': {'gpu': 0}}
        expected = {'assignments': {}, 'rejected': []}
        self.assertEqual(expected, run(request))
