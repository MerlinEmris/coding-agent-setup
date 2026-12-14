# Contributing

Read the [setup guide](SETUP.md) before changing the setup workflow. Keep each pull request focused on one fix or improvement. For a broad change, open a [GitHub issue](https://github.com/MerlinEmris/coding-agent-setup/issues) to discuss the problem and proposed scope before writing code.

## Run the tests

From the repository root, run the [repository tests](README.md#verify-this-repository) with Python 3.11 or later. The suite uses only the standard library.

```sh
python3 -B -m unittest discover -s tests -v
```

## Open a pull request

Describe what changed and why, list the checks you ran and their results, and link a related issue if there is one.

Follow the [code of conduct](CODE_OF_CONDUCT.md) in issues, pull requests, and reviews. Use the [security policy](SECURITY.md) to report suspected security issues privately.
