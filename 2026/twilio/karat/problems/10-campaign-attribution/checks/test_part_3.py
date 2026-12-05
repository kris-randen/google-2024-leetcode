import unittest

from service import run


class Part3Checks(unittest.TestCase):
    def test_replay_adds_no_value_and_ranking_is_per_tier(self):
        request = {'topK': 1,
         'campaigns': [{'id': 'a',
                        'start': 0,
                        'end': 2,
                        'priority': 0,
                        'segment': 'north',
                        'tier': 'free'},
                       {'id': 'b',
                        'start': 2,
                        'end': 4,
                        'priority': 0,
                        'segment': 'north',
                        'tier': 'free'},
                       {'id': 'p',
                        'start': 0,
                        'end': 5,
                        'priority': 0,
                        'segment': 'south',
                        'tier': 'pro'}],
         'events': [{'id': '1', 'at': 1, 'value': 4, 'segment': 'north'},
                    {'id': '2', 'at': 3, 'value': 4, 'segment': 'north'},
                    {'id': '1', 'at': 1, 'value': 4, 'segment': 'north'}]}
        expected = {'attribution': {'1': 'a', '2': 'b'},
         'totals': {'a': 4, 'b': 4},
         'ranking': {'free': ['a'], 'pro': []}}
        self.assertEqual(expected, run(request))

    def test_zero_limit_preserves_the_tier(self):
        request = {'topK': 0,
         'campaigns': [{'id': 'a',
                        'start': 0,
                        'end': 2,
                        'priority': 0,
                        'segment': 'north',
                        'tier': 'free'}],
         'events': [{'id': '1', 'at': 1, 'value': 1, 'segment': 'north'}]}
        expected = {'attribution': {'1': 'a'}, 'totals': {'a': 1}, 'ranking': {'free': []}}
        self.assertEqual(expected, run(request))
