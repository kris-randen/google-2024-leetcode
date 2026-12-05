import unittest

from service import run


class Part2Checks(unittest.TestCase):
    def test_repair_dirty_input_and_keep_deterministic_anomalies(self):
        request = {'window': [0, 8],
         'events': [{'seq': 4,
                     'id': '4',
                     'room': 'lab',
                     'person': 'bob',
                     'at': 5,
                     'action': 'enter'},
                    {'seq': 1,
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
                     'action': 'exit'},
                    {'seq': 1,
                     'id': '1',
                     'room': 'lab',
                     'person': 'ana',
                     'at': 1,
                     'action': 'enter'},
                    {'seq': 3,
                     'id': '3',
                     'room': 'lab',
                     'person': 'ana',
                     'at': 2,
                     'action': 'enter'},
                    {'seq': 5,
                     'id': '5',
                     'room': 'lab',
                     'person': 'zed',
                     'at': 6,
                     'action': 'exit'}]}
        expected = {'intervals': [['lab', 'ana', 1, 3], ['lab', 'bob', 5, 8]],
         'anomalies': [['lab', 'ana', 2, 'duplicate_enter'],
                       ['lab', 'zed', 6, 'unmatched_exit'],
                       ['lab', 'bob', 8, 'open_at_end']]}
        self.assertEqual(expected, run(request))

    def test_sequence_resolves_same_timestamp(self):
        request = {'window': [0, 8],
         'events': [{'seq': 3,
                     'id': '3',
                     'room': 'lab',
                     'person': 'ana',
                     'at': 3,
                     'action': 'exit'},
                    {'seq': 2,
                     'id': '2',
                     'room': 'lab',
                     'person': 'ana',
                     'at': 3,
                     'action': 'enter'}]}
        expected = {'intervals': [], 'anomalies': []}
        self.assertEqual(expected, run(request))
