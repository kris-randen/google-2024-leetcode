import unittest

from service import run


class Part1Checks(unittest.TestCase):
    def test_touching_sessions_share_no_instant(self):
        request = {'sessions': [{'tenant': 'atlas',
                       'start': 4,
                       'end': 8,
                       'tier': 'standard',
                       'units': 1},
                      {'tenant': 'atlas',
                       'start': 1,
                       'end': 4,
                       'tier': 'standard',
                       'units': 1}]}
        expected = {'tenants': {'atlas': {'peak': 1}}}
        self.assertEqual(expected, run(request))

    def test_tenants_count_independently(self):
        request = {'sessions': [{'tenant': 'a',
                       'start': 0,
                       'end': 3,
                       'tier': 'standard',
                       'units': 1},
                      {'tenant': 'a',
                       'start': 2,
                       'end': 5,
                       'tier': 'standard',
                       'units': 1},
                      {'tenant': 'b',
                       'start': 2,
                       'end': 5,
                       'tier': 'standard',
                       'units': 1}]}
        expected = {'tenants': {'a': {'peak': 2}, 'b': {'peak': 1}}}
        self.assertEqual(expected, run(request))

    def test_empty_sessions(self):
        request = {'sessions': []}
        expected = {'tenants': {}}
        self.assertEqual(expected, run(request))
