import unittest

from service import run


class Part3Checks(unittest.TestCase):
    def test_an_expiring_allow_leaves_another_active(self):
        request = {'rules': [{'subject': 'ana',
                    'kind': 'user',
                    'asset': 'media',
                    'action': 'read',
                    'start': 0,
                    'end': 4,
                    'effect': 'allow'},
                   {'subject': 'ana',
                    'kind': 'user',
                    'asset': 'media',
                    'action': 'read',
                    'start': 2,
                    'end': 7,
                    'effect': 'allow'},
                   {'subject': 'ana',
                    'kind': 'user',
                    'asset': 'other',
                    'action': 'read',
                    'start': 0,
                    'end': 8,
                    'effect': 'deny'}],
         'queries': [{'user': 'ana', 'at': 7, 'asset': 'media', 'action': 'read'},
                     {'user': 'ana', 'at': 4, 'asset': 'media', 'action': 'read'},
                     {'user': 'ana', 'at': 3, 'asset': 'other', 'action': 'read'},
                     {'user': 'ana', 'at': 0, 'asset': 'media', 'action': 'read'},
                     {'user': 'ana', 'at': 5, 'asset': 'media', 'action': 'read'}]}
        expected = {'allowed': [False, True, False, True, True]}
        self.assertEqual(expected, run(request))

    def test_allow_start_and_deny_expiry_share_a_timestamp(self):
        request = {'rules': [{'subject': 'ana',
                    'kind': 'user',
                    'asset': 'media',
                    'action': 'read',
                    'start': 4,
                    'end': 8,
                    'effect': 'allow'},
                   {'subject': 'ana',
                    'kind': 'user',
                    'asset': 'media',
                    'action': 'read',
                    'start': 1,
                    'end': 4,
                    'effect': 'deny'}],
         'queries': [{'user': 'ana', 'at': 4, 'asset': 'media', 'action': 'read'},
                     {'user': 'ana', 'at': 3, 'asset': 'media', 'action': 'read'}]}
        expected = {'allowed': [True, False]}
        self.assertEqual(expected, run(request))
