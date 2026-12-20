# whytho?

Your terminal said no. Ask whytho.

An AI-powered CLI that explains terminal errors and suggests fixes without leaving your terminal.

## Example

```console
$ python app.py
ModuleNotFoundError: No module named 'requests'

$ whytho

  The requests package isn't installed in your current environment.

  Suggested fix:
  python -m pip install requests
```

## Roadmap

- [ ] Capture terminal errors
- [ ] Generate plain-English explanations
- [ ] Suggest commands to fix errors
- [ ] Execute suggested commands with confirmation
- [ ] Add shell integration

## Status

Currently under development.
