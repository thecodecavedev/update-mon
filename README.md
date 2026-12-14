# update-mon

A small Python script that asks if you want to update your system every time you open a terminal.

When a new terminal opens, update-mon asks:

```
Would you like to update?(Yes/No)
```

Answer `yes` and it runs `sudo apt update && sudo apt upgrade` for you. Answer `no` and it leaves things alone.

## How it works

update-mon is a single script, `main.py`. It doesn't watch for terminals itself. Your shell starts it: when you add one line to your shell's startup file (`~/.bashrc` or `~/.zshrc`), the script runs each time a terminal opens.

When it runs:

1. It asks if you'd like to update.
2. Your answer is read case-insensitively, so `yes`, `Yes` and `YES` all work.
   - `yes`: prints "Updating", runs `sudo apt update && sudo apt upgrade`, then prints the output.
   - `no`: prints "not updating" and exits.
   - Anything else: prints "Could not understand input so won't update" and exits.

## Requirements

- A Debian-based Linux distribution that uses `apt` (Ubuntu, Debian, Linux Mint, Pop!_OS and similar)
- `sudo` access
- [uv](https://docs.astral.sh/uv/)
- Python 3.14 or newer (uv can install it for you)

## Installation

Clone the repository:

```bash
git clone https://github.com/thecodecavedev/update-mon.git
cd update-mon
```

update-mon has no dependencies, so it's ready to run.

## Usage

### Run it manually

From the project folder:

```bash
uv run main.py
```

From anywhere else:

```bash
uv run --project /path/to/update-mon /path/to/update-mon/main.py
```

### Run it every time you open a terminal

Find out which shell you use:

```bash
echo $SHELL
```

Then add the line below to the end of the matching startup file, replacing the path with where you cloned update-mon:

- bash: `~/.bashrc`
- zsh: `~/.zshrc`

```bash
uv run --project /path/to/update-mon /path/to/update-mon/main.py
```

Reload the file, or open a new terminal:

```bash
source ~/.bashrc   # or: source ~/.zshrc
```

If your terminal says `uv: command not found`, use the full path to uv. You can find it with:

```bash
which uv
```

## Known limitations

- **Only `yes` and `no` are accepted.** Short answers like `y` or `n` are treated as not understood, and nothing is updated.
- **apt's output appears only when the update has finished.** The script captures the output and prints it all at the end, so the terminal can look stuck during a long update.
- **apt's confirmation prompt is hidden.** `apt upgrade` asks "Do you want to continue? [Y/n]" before installing packages. Because the output is captured, that question isn't shown, and the terminal waits for an answer you can't see. Type `y` and press Enter to continue.
- **It runs in every new terminal.** New tabs and split panes count as new terminals, so you'll be asked each time.
- **A failed update shows a Python error.** If `apt` fails (for example a wrong sudo password or no internet connection), you'll see a Python traceback instead of a friendly message.
- **Debian-based systems only.** It uses `apt`, so it won't work on Fedora, Arch or macOS.
