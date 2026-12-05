import unittest

from service import run


class Part2Checks(unittest.TestCase):
    def test_terminal_state_survives_late_arrival_and_replay(self):
        request = {'events': [{'id': 'a',
                     'message': 'm',
                     'tenant': 't',
                     'version': 4,
                     'status': 'delivered'},
                    {'id': 'b',
                     'message': 'm',
                     'tenant': 't',
                     'version': 2,
                     'status': 'queued'},
                    {'id': 'a',
                     'message': 'm',
                     'tenant': 't',
                     'version': 4,
                     'status': 'delivered'}]}
        expected = {'messages': {'m': 'delivered'}, 'counts': {'t': {'delivered': 1}}}
        self.assertEqual(expected, run(request))

    def test_advance_version_even_when_status_is_unchanged(self):
        request = {'events': [{'id': 'a',
                     'message': 'm',
                     'tenant': 't',
                     'version': 2,
                     'status': 'sent'},
                    {'id': 'b',
                     'message': 'm',
                     'tenant': 't',
                     'version': 5,
                     'status': 'sent'},
                    {'id': 'c',
                     'message': 'm',
                     'tenant': 't',
                     'version': 4,
                     'status': 'failed'}]}
        expected = {'messages': {'m': 'sent'}, 'counts': {'t': {'sent': 1}}}
        self.assertEqual(expected, run(request))
