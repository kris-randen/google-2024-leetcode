import unittest

from service import run


class Part2Checks(unittest.TestCase):
    def test_priority_winner_expires_before_the_next_conversion(self):
        request = {'campaigns': [{'id': 'a',
                        'start': 0,
                        'end': 9,
                        'priority': 2,
                        'segment': 'north',
                        'tier': 'free'},
                       {'id': 'b',
                        'start': 2,
                        'end': 5,
                        'priority': 9,
                        'segment': 'north',
                        'tier': 'free'},
                       {'id': 'c',
                        'start': 1,
                        'end': 3,
                        'priority': 5,
                        'segment': 'north',
                        'tier': 'free'}],
         'events': [{'id': '2', 'at': 5, 'value': 1, 'segment': 'north'},
                    {'id': '1', 'at': 3, 'value': 4, 'segment': 'north'}]}
        expected = {'attribution': {'1': 'b', '2': 'a'}, 'totals': {'a': 1, 'b': 4}}
        self.assertEqual(expected, run(request))

    def test_exact_priority_and_start_ties_break_by_id(self):
        request = {'campaigns': [{'id': 'z',
                        'start': 0,
                        'end': 5,
                        'priority': 1,
                        'segment': 'north',
                        'tier': 'free'},
                       {'id': 'b',
                        'start': 0,
                        'end': 5,
                        'priority': 1,
                        'segment': 'north',
                        'tier': 'free'},
                       {'id': 'a',
                        'start': 1,
                        'end': 5,
                        'priority': 1,
                        'segment': 'north',
                        'tier': 'free'}],
         'events': [{'id': '1', 'at': 2, 'value': 1, 'segment': 'north'}]}
        expected = {'attribution': {'1': 'b'}, 'totals': {'b': 1}}
        self.assertEqual(expected, run(request))
