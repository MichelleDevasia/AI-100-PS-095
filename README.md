# PS-095 | Housing society maintenance billing

Week 1 covers the design of a command-file accounting engine in Python 3.10+. There is no UI or runnable billing engine yet.

Start with the [design and rule index](docs/design.md), then read the [architecture](docs/architecture.md). See [team assignments](docs/contributions.md) and [how to contribute](CONTRIBUTING.md).

## Check the scaffold

From the repository root, run `python -m unittest discover -v`. Eight skipped cases represent planned checks. No accounting behavior has been tested yet. No third-party packages are required.

## Week 2 data

Keep original files in `data/input/`, supplied results in `data/expected/` and generated reports in `output/`. Git ignores their contents to keep resident and payment data private. Use synthetic examples in pull requests.
