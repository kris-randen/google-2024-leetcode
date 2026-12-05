import unittest

from service import run


class Part2Checks(unittest.TestCase):
    def test_lowest_free_id_differs_from_earliest_finish(self):
        request = {'jobs': [{'id': 'a', 'start': 0, 'end': 4, 'pool': 'gpu'},
                  {'id': 'b', 'start': 1, 'end': 3, 'pool': 'gpu'},
                  {'id': 'c', 'start': 5, 'end': 7, 'pool': 'gpu'},
                  {'id': 'd', 'start': 1, 'end': 8, 'pool': 'cpu'}]}
        expected = {'assignments': {'a': 'gpu:1', 'b': 'gpu:2', 'c': 'gpu:1', 'd': 'cpu:1'},
         'rejected': []}
        self.assertEqual(expected, run(request))

    def test_default_and_explicit_general_share_a_pool(self):
        request = {'jobs': [{'id': 'a', 'start': 0, 'end': 4},
                  {'id': 'b', 'start': 2, 'end': 6, 'pool': 'general'}]}
        expected = {'assignments': {'a': 'general:1', 'b': 'general:2'}, 'rejected': []}
        self.assertEqual(expected, run(request))
