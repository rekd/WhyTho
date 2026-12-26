# whytho?

Your terminal said no. Ask whytho.

An AI-powered CLI that explains terminal errors and suggests fixes without leaving your terminal.

## Installation

Clone the repository and install the package:

```console
git clone https://github.com/rekd/WhyTho.git
cd WhyTho
pip install .
```

This installs the `whytho` command along with its dependencies. For development, use `pip install -e .` instead so changes take effect without reinstalling.

## Setup

Copy `.env.example` to `.env` in the project root and add your [Gemini](https://aistudio.google.com/) API key:

   ```console
   cp .env.example .env
   ```

   ```env
   GEMINI_API_KEY=your_api_key_here
   ```

## Usage

Pass an error message as an argument:

```console
$ whytho "ModuleNotFoundError: No module named 'requests'"
```

whytho prints a panel containing the received error, an explanation of what broke, a suggested fix command (if one exists), and the reason it works:

```console
╭────────────────────── whytho ──────────────────────╮
│ Received Error                                     │
│ ModuleNotFoundError: No module named 'requests'    │
│                                                    │
│ Explanation                                        │
│ The requests package is not installed.             │
│                                                    │
│ Command                                            │
│ pip install requests                               │
│                                                    │
│ Reason                                             │
│ Installs the missing package into your environment.│
╰────────────────────────────────────────────────────╯
```

If the error requires a code edit instead of a command, the `Command` section is omitted and the reason explains what to change.

When a command is suggested, whytho asks whether you want to run it:

```console
Do you want to run the suggested command? (y/n):
```

Nothing is executed unless you answer `y`.

### Run a command and explain failures

Run a command through whytho with `run` (or `-r`). If the command fails, its error output is sent to whytho for an explanation:

```console
$ whytho run python app.py
```

If the command succeeds, its output is printed and whytho exits with code 0.

## Roadmap

- [x] Capture terminal errors
- [x] Generate plain-English explanations
- [x] Suggest commands to fix errors
- [x] Execute suggested commands with confirmation
- [ ] Add shell integration

## Status

Currently under development.
