import unittest

from service import run


class Part1Checks(unittest.TestCase):
    def test_one_person_can_be_tracked_in_separate_rooms(self):
        request = {'window': [0, 8],
         'events': [{'seq': 1,
                     'id': '1',
                     'room': 'lab',
                     'person': 'ana',
                     'at': 1,
                     'action': 'enter'},
                    {'seq': 3,
                     'id': '3',
                     'room': 'other',
                     'person': 'ana',
                     'at': 2,
                     'action': 'enter'},
                    {'seq': 2,
                     'id': '2',
                     'room': 'lab',
                     'person': 'ana',
                     'at': 3,
                     'action': 'exit'},
                    {'seq': 4,
                     'id': '4',
                     'room': 'other',
                     'person': 'ana',
                     'at': 4,
                     'action': 'exit'}]}
        expected = {'intervals': [['lab', 'ana', 1, 3], ['other', 'ana', 2, 4]],
         'anomalies': []}
        self.assertEqual(expected, run(request))

    def test_zero_length_does_not_create_presence(self):
        request = {'window': [0, 8],
         'events': [{'seq': 1,
                     'id': '1',
                     'room': 'lab',
                     'person': 'ana',
                     'at': 2,
                     'action': 'enter'},
                    {'seq': 2,
                     'id': '2',
                     'room': 'lab',
                     'person': 'ana',
                     'at': 2,
                     'action': 'exit'}]}
        expected = {'intervals': [], 'anomalies': []}
        self.assertEqual(expected, run(request))
