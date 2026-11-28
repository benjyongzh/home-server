import unittest
from app import summarize


class SummaryTests(unittest.TestCase):
    def test_empty_bambuddy(self):
        self.assertEqual(summarize([], [], {'total_prints': 0}), {
            'printer_state': 'No printers', 'progress': '—', 'remaining': '—', 'print_totals': 0,
        })

    def test_active_printer(self):
        result = summarize([{'id': 1, 'name': 'Workshop'}], [
            {'id': 1, 'name': 'Workshop', 'connected': True, 'state': 'RUNNING', 'progress': 45, 'remaining_time': 3600},
        ], {'total_prints': 12})
        self.assertEqual(result, {'printer_state': 'Running', 'progress': '45%', 'remaining': '60 min', 'print_totals': 12})

    def test_multiple_active_printers_identifies_shown_progress(self):
        result = summarize([{'id': 1, 'name': 'A'}, {'id': 2, 'name': 'B'}], [
            {'id': 1, 'name': 'A', 'connected': True, 'state': 'RUNNING', 'progress': 20, 'remaining_time': 1200},
            {'id': 2, 'name': 'B', 'connected': True, 'state': 'RUNNING', 'progress': 70, 'remaining_time': 600},
        ], {'total_prints': 3})
        self.assertEqual(result['printer_state'], 'A: Running (+1)')
        self.assertEqual(result['progress'], '20%')
        self.assertEqual(result['remaining'], '20 min')


if __name__ == '__main__':
    unittest.main()
