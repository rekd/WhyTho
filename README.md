# whytho?

Your terminal said no. Ask whytho.

An AI-powered CLI that explains terminal errors in plain English and suggests fixes without leaving your terminal.

## Example

```console
$ whytho run python app.py
Traceback (most recent call last):
  File "app.py", line 1, in <module>
    import requests
ModuleNotFoundError: No module named 'requests'

╭──────────────────────── whytho ────────────────────────╮
│                                                        │
│ Received Error                                         │
│ ModuleNotFoundError: No module named 'requests'        │
│                                                        │
│ Explanation                                            │
│ The Python requests module is not installed in your    │
│ environment.                                           │
│                                                        │
│ Command                                                │
│ pip install requests                                   │
│                                                        │
│ Reason                                                 │
│ Installs the requests package so your script can       │
│ import and use it.                                     │
│                                                        │
╰────────────────────────────────────────────────────────╯
Do you want to run the suggested command? (y/n):
```

If an error requires editing your source code instead of running a terminal command, `whytho` omits the command and skips the execution prompt.

## Installation

Requires Python 3.10+ and a free API key from [Google AI Studio](https://aistudio.google.com/).

### 1. Install pipx

If you do not already have `pipx`:

Windows (PowerShell):

```powershell
python -m pip install --user pipx
python -m pipx ensurepath
```

macOS / Linux:

```bash
python3 -m pip install --user pipx
python3 -m pipx ensurepath
```

Restart your terminal after running `ensurepath` so the updated `PATH` takes effect.

### 2. Install whytho

```bash
git clone https://github.com/rekd/WhyTho.git
cd WhyTho
pipx install .
```

If you are modifying the code locally and want changes to apply immediately:

```bash
pipx install -e .
```

### 3. Configure your API key

Set `GEMINI_API_KEY` as an environment variable so `whytho` can access it from any folder.

Windows (PowerShell):

```powershell
[Environment]::SetEnvironmentVariable("GEMINI_API_KEY", "your_api_key_here", "User")
```

macOS / Linux (Bash / Zsh):

```bash
export GEMINI_API_KEY="your_api_key_here"
```

*(Restart your terminal after setting a persistent environment variable on Windows, or place `GEMINI_API_KEY=your_api_key_here` in a `.env` file in your current working directory.)*

## Usage

Run any command through `whytho` to automatically catch and explain failures:

```bash
whytho run python app.py
whytho -r git checkout nonexistent-branch
```

Or pass an error message directly:

```bash
whytho "ModuleNotFoundError: No module named 'requests'"
```

## Roadmap

- [x] Capture terminal errors (`whytho run`)
- [x] Generate plain-English explanations
- [x] Suggest commands to fix errors
- [x] Execute suggested commands with confirmation
- [ ] Shell integration

## Built with

- Python
- Rich
- Google Gemini API

## License

MIT
