import unittest

from service import run


class Part2Checks(unittest.TestCase):
    def test_first_place_count_breaks_a_points_tie(self):
        request = {'weights': [2, 1],
         'ballots': [{'id': '1', 'tier': 'free', 'ranks': ['z', 'a']},
                     {'id': '2', 'tier': 'free', 'ranks': ['m', 'a']}]}
        expected = {'ranking': {'free': ['m', 'z', 'a']}}
        self.assertEqual(expected, run(request))

    def test_a_position_past_the_policy_adds_zero(self):
        request = {'weights': [4],
         'ballots': [{'id': '1', 'tier': 'free', 'ranks': ['b', 'a']}]}
        expected = {'ranking': {'free': ['b']}}
        self.assertEqual(expected, run(request))
