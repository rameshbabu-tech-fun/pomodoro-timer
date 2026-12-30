"""A simple beginner-friendly Pomodoro focus timer (CLI)."""

import argparse
import time


LONG_BREAK_INTERVAL = 4
PHASE_LABELS = {
    "focus": "Focus",
    "break": "Break",
    "long_break": "Long Break",
}


def format_time(seconds: int) -> str:
    """Format seconds as MM:SS."""
    seconds = max(0, int(seconds))
    minutes, secs = divmod(seconds, 60)
    return f"{minutes:02d}:{secs:02d}"


def get_phase_label(phase: str) -> str:
    """Return a human-readable label for the given phase."""
    return PHASE_LABELS.get(phase, phase.replace("_", " ").title())


def next_phase(
    current_phase: str,
    sessions_completed: int,
    long_break_interval: int = LONG_BREAK_INTERVAL,
) -> tuple[str, int]:
    """Switch between focus and break phases and update the completed count.

    After every ``long_break_interval`` focus sessions, transitions to a
    ``long_break`` instead of a short ``break``.
    """
    if current_phase == "focus":
        sessions_completed += 1
        if sessions_completed % long_break_interval == 0:
            return "long_break", sessions_completed
        return "break", sessions_completed
    return "focus", sessions_completed


def get_phase_duration(
    phase: str,
    focus_seconds: int,
    break_seconds: int,
    long_break_seconds: int = 15 * 60,
) -> int:
    """Return the duration in seconds for the given phase."""
    if phase == "focus":
        return focus_seconds
    if phase == "long_break":
        return long_break_seconds
    return break_seconds


def run_countdown(
    phase: str,
    remaining_seconds: int,
    sessions_completed: int,
) -> tuple[str, int]:
    """Run the countdown loop.

    Returns a tuple of (status, remaining_seconds):
    - ("completed", 0) when the timer reaches zero
    - ("paused", remaining_seconds) when the user presses Ctrl+C
    """
    label = get_phase_label(phase)

    try:
        while remaining_seconds > 0:
            display = (
                f"\r{label:<10} | {format_time(remaining_seconds)} | "
                f"Sessions: {sessions_completed}  (Ctrl+C to pause)"
            )
            print(display, end="", flush=True)
            time.sleep(1)
            remaining_seconds -= 1

        print(
            f"\r{label:<10} | 00:00 | Sessions: {sessions_completed}  Done!              "
        )
        print("\a", end="", flush=True)  # Terminal bell sound
        return "completed", 0
    except KeyboardInterrupt:
        print()  # Move to a new line after ^C
        return "paused", remaining_seconds


def ask_pause_action() -> str:
    """Ask the user what to do while the timer is paused."""
    while True:
        choice = (
            input("Paused -> [r]esume, [x] reset, [s]kip phase, [q]uit: ")
            .strip()
            .lower()
        )
        if choice in {"r", "x", "s", "q"}:
            return choice
        print("Please enter r, x, s, or q.")


def parse_args() -> argparse.Namespace:
    """Parse optional CLI arguments."""
    parser = argparse.ArgumentParser(description="Simple Pomodoro focus timer.")
    parser.add_argument(
        "--focus",
        type=float,
        default=25.0,
        help="Focus duration in minutes (default: 25)",
    )
    parser.add_argument(
        "--break",
        dest="break_minutes",
        type=float,
        default=5.0,
        help="Short break duration in minutes (default: 5)",
    )
    parser.add_argument(
        "--long-break",
        dest="long_break_minutes",
        type=float,
        default=15.0,
        help=(
            f"Long break duration in minutes after every {LONG_BREAK_INTERVAL} "
            "focus sessions (default: 15)"
        ),
    )
    args = parser.parse_args()
    if args.focus <= 0 or args.break_minutes <= 0 or args.long_break_minutes <= 0:
        parser.error("Focus and break durations must be greater than 0.")
    return args


def main() -> None:
    """Run the interactive Pomodoro timer loop."""
    args = parse_args()
    focus_seconds = max(1, round(args.focus * 60))
    break_seconds = max(1, round(args.break_minutes * 60))
    long_break_seconds = max(1, round(args.long_break_minutes * 60))

    phase = "focus"
    sessions_completed = 0
    remaining_seconds = get_phase_duration(
        phase, focus_seconds, break_seconds, long_break_seconds
    )

    print("=== Pomodoro Timer ===")
    print(
        f"Focus: {format_time(focus_seconds)} | "
        f"Break: {format_time(break_seconds)} | "
        f"Long Break: {format_time(long_break_seconds)} "
        f"(every {LONG_BREAK_INTERVAL} focus sessions)"
    )
    print("Tip: press Ctrl+C during a countdown to pause, reset, skip, or quit.\n")

    while True:
        label = get_phase_label(phase)
        ready = input(
            f"Ready for {label} ({format_time(remaining_seconds)})? "
            "Press Enter to start or type 'q' to quit: "
        ).strip().lower()
        if ready == "q":
            break

        while True:
            status, remaining_seconds = run_countdown(
                phase, remaining_seconds, sessions_completed
            )

            if status == "completed":
                phase, sessions_completed = next_phase(phase, sessions_completed)
                remaining_seconds = get_phase_duration(
                    phase, focus_seconds, break_seconds, long_break_seconds
                )
                if phase == "long_break":
                    print(
                        f"Awesome work! Focus sessions completed: {sessions_completed}. "
                        "Time for a long break!\n"
                    )
                elif phase == "break":
                    print(
                        f"Great job! Focus sessions completed: {sessions_completed}. "
                        "Time for a break.\n"
                    )
                else:
                    print("Break over! Ready for the next focus session.\n")
                break

            action = ask_pause_action()
            if action == "r":
                continue
            if action == "x":
                remaining_seconds = get_phase_duration(
                    phase, focus_seconds, break_seconds, long_break_seconds
                )
                print(f"Reset {label} to {format_time(remaining_seconds)}.\n")
                break
            if action == "s":
                phase, sessions_completed = next_phase(phase, sessions_completed)
                remaining_seconds = get_phase_duration(
                    phase, focus_seconds, break_seconds, long_break_seconds
                )
                print(f"Skipped to next phase: {get_phase_label(phase)}.\n")
                break
            if action == "q":
                print(f"\nGoodbye! Focus sessions completed today: {sessions_completed}")
                return

    print(f"\nGoodbye! Focus sessions completed today: {sessions_completed}")


if __name__ == "__main__":
    main()
