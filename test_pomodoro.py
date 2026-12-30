"""Unit tests for the Pomodoro timer helper functions."""

import unittest

from pomodoro import format_time, get_phase_duration, get_phase_label, next_phase


class TestPomodoro(unittest.TestCase):
    def test_format_time(self) -> None:
        self.assertEqual(format_time(1500), "25:00")
        self.assertEqual(format_time(305), "05:05")
        self.assertEqual(format_time(0), "00:00")
        self.assertEqual(format_time(-5), "00:00")

    def test_get_phase_label(self) -> None:
        self.assertEqual(get_phase_label("focus"), "Focus")
        self.assertEqual(get_phase_label("break"), "Break")
        self.assertEqual(get_phase_label("long_break"), "Long Break")

    def test_next_phase_from_focus(self) -> None:
        phase, sessions = next_phase("focus", 0)
        self.assertEqual(phase, "break")
        self.assertEqual(sessions, 1)

    def test_next_phase_long_break_after_four_sessions(self) -> None:
        phase, sessions = next_phase("focus", 3)
        self.assertEqual(phase, "long_break")
        self.assertEqual(sessions, 4)

    def test_next_phase_long_break_repeats_every_four_sessions(self) -> None:
        phase, sessions = next_phase("focus", 7)
        self.assertEqual(phase, "long_break")
        self.assertEqual(sessions, 8)

    def test_next_phase_from_break(self) -> None:
        phase, sessions = next_phase("break", 2)
        self.assertEqual(phase, "focus")
        self.assertEqual(sessions, 2)

    def test_next_phase_from_long_break(self) -> None:
        phase, sessions = next_phase("long_break", 4)
        self.assertEqual(phase, "focus")
        self.assertEqual(sessions, 4)

    def test_get_phase_duration(self) -> None:
        self.assertEqual(get_phase_duration("focus", 1500, 300, 900), 1500)
        self.assertEqual(get_phase_duration("break", 1500, 300, 900), 300)
        self.assertEqual(get_phase_duration("long_break", 1500, 300, 900), 900)


if __name__ == "__main__":
    unittest.main()
