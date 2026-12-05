import unittest

from service import run


class Part1Checks(unittest.TestCase):
    def test_the_end_of_a_direct_grant_is_exclusive(self):
        request = {'rules': [{'subject': 'ana',
                    'kind': 'user',
                    'asset': 'media',
                    'action': 'read',
                    'start': 0,
                    'end': 8,
                    'effect': 'allow'}],
         'queries': [{'user': 'ana', 'at': 0, 'asset': 'media', 'action': 'read'},
                     {'user': 'ana', 'at': 8, 'asset': 'media', 'action': 'read'},
                     {'user': 'bob', 'at': 3, 'asset': 'media', 'action': 'read'}]}
        expected = {'allowed': [True, False, False]}
        self.assertEqual(expected, run(request))

    def test_action_and_asset_both_constrain_access(self):
        request = {'rules': [{'subject': 'ana',
                    'kind': 'user',
                    'asset': 'media',
                    'action': 'read',
                    'start': 0,
                    'end': 8,
                    'effect': 'allow'}],
         'queries': [{'user': 'ana', 'at': 3, 'asset': 'media', 'action': 'write'},
                     {'user': 'ana', 'at': 3, 'asset': 'other', 'action': 'read'}]}
        expected = {'allowed': [False, False]}
        self.assertEqual(expected, run(request))
