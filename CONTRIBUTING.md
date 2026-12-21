# Contributing

This repository is only the catalog. To improve a plugin, open an issue or pull request in that plugin's own repository (links in README.md).

To add a plugin to the catalog: add an entry to `.claude-plugin/marketplace.json` with a `url` source, add a row to README.md and README.ar.md, then run `claude plugin validate .` and `python3 tools/privacy_check.py`.
