import unittest

from service import run


class Part2Checks(unittest.TestCase):
    def test_ready_jobs_outrank_unavailable_jobs(self):
        request = {'operations': [{'op': 'submit',
                         'id': 'slow',
                         'readyAt': 9,
                         'priority': 100},
                        {'op': 'submit', 'id': 'first', 'priority': 5},
                        {'op': 'submit', 'id': 'second', 'priority': 5},
                        {'op': 'poll', 'now': 1, 'k': 2},
                        {'op': 'poll', 'now': 9, 'k': 1}]}
        expected = {'polls': [['first', 'second'], ['slow']]}
        self.assertEqual(expected, run(request))

    def test_priority_is_evaluated_among_all_ready_jobs(self):
        request = {'operations': [{'op': 'submit', 'id': 'a', 'priority': 1},
                        {'op': 'submit', 'id': 'b', 'priority': 9, 'readyAt': 4},
                        {'op': 'poll', 'now': 4, 'k': 2}]}
        expected = {'polls': [['b', 'a']]}
        self.assertEqual(expected, run(request))
