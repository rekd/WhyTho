# whytho?

Your terminal said no. Ask whytho.

An AI-powered CLI that explains terminal errors and suggests fixes without leaving your terminal.

## Setup

1. Install the dependencies:

   ```console
   pip install -r requirements.txt
   ```

2. Create a `.env` file in the project root and add your [Groq](https://console.groq.com/) API key:

   ```env
   GROQ_API_KEY=your_api_key_here
   ```

## Usage

Pass the error message as an argument:

```console
$ python main.py "ModuleNotFoundError: No module named 'requests'"
Received error: ModuleNotFoundError: No module named 'requests'
Explanation: The requests package is not installed in your current environment.
Command: pip install requests
Reason: Installs the missing package into your Python environment.
```

If no terminal command can fix the error, the `Command:` line is omitted and the reason explains what to change in your code.

## Roadmap

- [x] Capture terminal errors
- [x] Generate plain-English explanations
- [x] Suggest commands to fix errors
- [ ] Execute suggested commands with confirmation
- [ ] Add shell integration

## Status

Currently under development.
