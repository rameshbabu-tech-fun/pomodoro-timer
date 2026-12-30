"""A simple beginner-friendly Pomodoro focus timer (CLI)."""

import argparse
import time


def format_time(seconds: int) -> str:
    """Format seconds as MM:SS."""
    seconds = max(0, int(seconds))
    minutes, secs = divmod(seconds, 60)
    return f"{minutes:02d}:{secs:02d}"


def next_phase(current_phase: str, sessions_completed: int) -> tuple[str, int]:
    """Switch between focus and break phases and update the completed count."""
    if current_phase == "focus":
        return "break", sessions_completed + 1
    return "focus", sessions_completed


def get_phase_duration(phase: str, focus_seconds: int, break_seconds: int) -> int:
    """Return the duration in seconds for the given phase."""
    return focus_seconds if phase == "focus" else break_seconds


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
    label = "Focus" if phase == "focus" else "Break"

    try:
        while remaining_seconds > 0:
            display = (
                f"\r{label:<5} | {format_time(remaining_seconds)} | "
                f"Sessions: {sessions_completed}  (Ctrl+C to pause)"
            )
            print(display, end="", flush=True)
            time.sleep(1)
            remaining_seconds -= 1

        print(
            f"\r{label:<5} | 00:00 | Sessions: {sessions_completed}  Done!              "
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
        help="Break duration in minutes (default: 5)",
    )
    args = parser.parse_args()
    if args.focus <= 0 or args.break_minutes <= 0:
        parser.error("Focus and break durations must be greater than 0.")
    return args


def main() -> None:
    """Run the interactive Pomodoro timer loop."""
    args = parse_args()
    focus_seconds = max(1, round(args.focus * 60))
    break_seconds = max(1, round(args.break_minutes * 60))

    phase = "focus"
    sessions_completed = 0
    remaining_seconds = get_phase_duration(phase, focus_seconds, break_seconds)

    print("=== Pomodoro Timer ===")
    print(
        f"Focus: {format_time(focus_seconds)} | Break: {format_time(break_seconds)}"
    )
    print("Tip: press Ctrl+C during a countdown to pause, reset, skip, or quit.\n")

    while True:
        label = "Focus" if phase == "focus" else "Break"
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
                    phase, focus_seconds, break_seconds
                )
                if phase == "break":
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
                    phase, focus_seconds, break_seconds
                )
                print(f"Reset {label} to {format_time(remaining_seconds)}.\n")
                break
            if action == "s":
                phase, sessions_completed = next_phase(phase, sessions_completed)
                remaining_seconds = get_phase_duration(
                    phase, focus_seconds, break_seconds
                )
                print(f"Skipped to next phase: {phase}.\n")
                break
            if action == "q":
                print(f"\nGoodbye! Focus sessions completed today: {sessions_completed}")
                return

    print(f"\nGoodbye! Focus sessions completed today: {sessions_completed}")


if __name__ == "__main__":
    main()
