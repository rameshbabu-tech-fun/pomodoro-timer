# Pomodoro Timer (Python)

A small, beginner-friendly command-line Pomodoro timer built with Python's standard library. No extra packages needed!

## How to Run

```bash
python3 pomodoro.py
```

Custom focus, short break, and long break lengths (in minutes):

```bash
python3 pomodoro.py --focus 15 --break 3 --long-break 10
```

After every **4 focus sessions**, the timer automatically gives you a longer break (15 minutes by default).

Quick test run (6-second focus, 3-second short break, 6-second long break):

```bash
python3 pomodoro.py --focus 0.1 --break 0.05 --long-break 0.1
```

## Controls

- **Enter** — Start the timer
- **Ctrl+C** — Pause the timer and open the menu:
  - `r` — Resume from where you paused
  - `x` — Reset the current phase
  - `s` — Skip to the next phase
  - `q` — Quit and see how many focus sessions you finished

## Run Tests

```bash
python3 -m unittest test_pomodoro.py
```

## Ideas to Try Next

- Save completed sessions to a text or JSON file with today's date.
- Add a task label so you know what you're focusing on.
