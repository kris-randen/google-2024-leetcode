import unittest

from service import run


class Part3Checks(unittest.TestCase):
    def test_a_replacement_moves_tiers_and_removes_the_old_vote(self):
        request = {'weights': [3, 1],
         'topK': 1,
         'ballots': [{'id': '1', 'tier': 'free', 'ranks': ['b', 'a']},
                     {'id': '2', 'tier': 'free', 'ranks': ['c']},
                     {'id': '1', 'tier': 'pro', 'ranks': ['z']},
                     {'id': '1', 'tier': 'pro', 'ranks': ['z']}]}
        expected = {'ranking': {'free': ['c'], 'pro': ['z']}}
        self.assertEqual(expected, run(request))

    def test_zero_limit_preserves_live_tiers(self):
        request = {'topK': 0,
         'ballots': [{'id': '1', 'tier': 'pro', 'ranks': ['a']},
                     {'id': '1', 'tier': 'free', 'ranks': ['b']}]}
        expected = {'ranking': {'free': []}}
        self.assertEqual(expected, run(request))
