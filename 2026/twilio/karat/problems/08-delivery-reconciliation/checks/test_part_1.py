import unittest

from service import run


class Part1Checks(unittest.TestCase):
    def test_count_only_current_statuses(self):
        request = {'events': [{'id': 'a',
                     'message': 'm',
                     'tenant': 't',
                     'version': 1,
                     'status': 'queued'},
                    {'id': 'b',
                     'message': 'm',
                     'tenant': 't',
                     'version': 2,
                     'status': 'sent'},
                    {'id': 'c',
                     'message': 'n',
                     'tenant': 't',
                     'version': 1,
                     'status': 'queued'}]}
        expected = {'messages': {'m': 'sent', 'n': 'queued'},
         'counts': {'t': {'sent': 1, 'queued': 1}}}
        self.assertEqual(expected, run(request))

    def test_tenants_keep_separate_counts(self):
        request = {'events': [{'id': 'a',
                     'message': 'm',
                     'tenant': 't',
                     'version': 1,
                     'status': 'sent'},
                    {'id': 'b',
                     'message': 'n',
                     'tenant': 'u',
                     'version': 1,
                     'status': 'sent'}]}
        expected = {'messages': {'m': 'sent', 'n': 'sent'},
         'counts': {'t': {'sent': 1}, 'u': {'sent': 1}}}
        self.assertEqual(expected, run(request))
