"""Unit tests for the Pomodoro timer helper functions."""

import unittest

from pomodoro import format_time, get_phase_duration, next_phase


class TestPomodoro(unittest.TestCase):
    def test_format_time(self) -> None:
        self.assertEqual(format_time(1500), "25:00")
        self.assertEqual(format_time(305), "05:05")
        self.assertEqual(format_time(0), "00:00")
        self.assertEqual(format_time(-5), "00:00")

    def test_next_phase_from_focus(self) -> None:
        phase, sessions = next_phase("focus", 0)
        self.assertEqual(phase, "break")
        self.assertEqual(sessions, 1)

    def test_next_phase_from_break(self) -> None:
        phase, sessions = next_phase("break", 2)
        self.assertEqual(phase, "focus")
        self.assertEqual(sessions, 2)

    def test_get_phase_duration(self) -> None:
        self.assertEqual(get_phase_duration("focus", 1500, 300), 1500)
        self.assertEqual(get_phase_duration("break", 1500, 300), 300)


if __name__ == "__main__":
    unittest.main()
