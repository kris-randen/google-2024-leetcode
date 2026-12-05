import unittest

from service import run


class Part2Checks(unittest.TestCase):
    def test_a_group_deny_overrides_a_direct_allow(self):
        request = {'groups': {'ana': ['team']},
         'rules': [{'subject': 'ana',
                    'kind': 'user',
                    'asset': 'media',
                    'action': 'read',
                    'start': 0,
                    'end': 8,
                    'effect': 'allow'},
                   {'subject': 'team',
                    'kind': 'group',
                    'asset': 'media',
                    'action': 'read',
                    'start': 2,
                    'end': 5,
                    'effect': 'deny'}],
         'queries': [{'user': 'ana', 'at': 1, 'asset': 'media', 'action': 'read'},
                     {'user': 'ana', 'at': 2, 'asset': 'media', 'action': 'read'},
                     {'user': 'ana', 'at': 5, 'asset': 'media', 'action': 'read'}]}
        expected = {'allowed': [True, False, True]}
        self.assertEqual(expected, run(request))

    def test_a_user_id_does_not_imply_group_membership(self):
        request = {'rules': [{'subject': 'ana',
                    'kind': 'group',
                    'asset': 'media',
                    'action': 'read',
                    'start': 0,
                    'end': 8,
                    'effect': 'allow'}],
         'queries': [{'user': 'ana', 'at': 3, 'asset': 'media', 'action': 'read'}]}
        expected = {'allowed': [False]}
        self.assertEqual(expected, run(request))
