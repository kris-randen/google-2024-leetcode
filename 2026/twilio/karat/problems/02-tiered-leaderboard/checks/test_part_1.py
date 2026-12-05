import unittest

from service import run


class Part1Checks(unittest.TestCase):
    def test_tied_first_choices_sort_by_id(self):
        request = {'ballots': [{'id': '1', 'tier': 'standard', 'ranks': ['b']},
                     {'id': '2', 'tier': 'standard', 'ranks': ['a']}]}
        expected = {'ranking': {'standard': ['a', 'b']}}
        self.assertEqual(expected, run(request))

    def test_first_choices_count_within_their_own_tier(self):
        request = {'ballots': [{'id': '1', 'tier': 'pro', 'ranks': ['z', 'b']},
                     {'id': '2', 'tier': 'free', 'ranks': ['b']}]}
        expected = {'ranking': {'pro': ['z'], 'free': ['b']}}
        self.assertEqual(expected, run(request))
