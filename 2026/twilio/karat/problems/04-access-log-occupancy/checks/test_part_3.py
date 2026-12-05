import unittest

from service import run


class Part3Checks(unittest.TestCase):
    def test_gaps_include_unobserved_rooms(self):
        request = {'window': [0, 8],
         'events': [{'seq': 2,
                     'id': '2',
                     'room': 'lab',
                     'person': 'ana',
                     'at': 3,
                     'action': 'exit'},
                    {'seq': 1,
                     'id': '1',
                     'room': 'lab',
                     'person': 'ana',
                     'at': 1,
                     'action': 'enter'}],
         'minimum': {'lab': 1, 'empty': 1, 'optional': 0}}
        expected = {'intervals': [['lab', 'ana', 1, 3]],
         'anomalies': [],
         'understaffed': {'lab': [[0, 1], [3, 8]],
                          'empty': [[0, 8]],
                          'optional': []}}
        self.assertEqual(expected, run(request))

    def test_a_changing_below_threshold_headcount_is_one_gap(self):
        request = {'window': [0, 8],
         'events': [{'seq': 1,
                     'id': '1',
                     'room': 'lab',
                     'person': 'ana',
                     'at': 1,
                     'action': 'enter'},
                    {'seq': 2,
                     'id': '2',
                     'room': 'lab',
                     'person': 'ana',
                     'at': 3,
                     'action': 'exit'}],
         'minimum': {'lab': 2}}
        expected = {'intervals': [['lab', 'ana', 1, 3]],
         'anomalies': [],
         'understaffed': {'lab': [[0, 8]]}}
        self.assertEqual(expected, run(request))
