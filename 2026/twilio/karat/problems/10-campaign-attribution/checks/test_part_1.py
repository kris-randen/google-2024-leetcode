import unittest

from service import run


class Part1Checks(unittest.TestCase):
    def test_touching_windows_give_credit_to_the_second(self):
        request = {'campaigns': [{'id': 'a',
                        'start': 0,
                        'end': 3,
                        'priority': 0,
                        'segment': 'north',
                        'tier': 'free'},
                       {'id': 'b',
                        'start': 3,
                        'end': 7,
                        'priority': 0,
                        'segment': 'north',
                        'tier': 'free'}],
         'events': [{'id': '1', 'at': 3, 'value': 5, 'segment': 'north'}]}
        expected = {'attribution': {'1': 'b'}, 'totals': {'b': 5}}
        self.assertEqual(expected, run(request))

    def test_segment_mismatch_has_no_attribution(self):
        request = {'campaigns': [{'id': 'a',
                        'start': 0,
                        'end': 3,
                        'priority': 0,
                        'segment': 'north',
                        'tier': 'free'}],
         'events': [{'id': '1', 'at': 1, 'value': 1, 'segment': 'south'}]}
        expected = {'attribution': {'1': None}, 'totals': {}}
        self.assertEqual(expected, run(request))
