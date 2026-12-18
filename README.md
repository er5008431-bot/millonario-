# DevKit — Developer Toolkit

A lightweight, open-source toolkit designed to help developers inspect, analyze, and improve their software projects.

## Features

- **Project Summary:** Analyze project files, extensions, and total size.
- **TODO Scanner:** Find TODO, FIXME, and XXX markers in source code.
- **Large File Finder:** Identify files that may need optimization.
- **Privacy First:** All analysis runs locally on your machine.
- **Lightweight:** Built with Python's standard library.

## Requirements

- Python 3.9 or newer.

## Installation

Clone the repository:

    git clone https://github.com/er5008431-bot/millonario-.git

Navigate to the project directory:

    cd millonario-

Install DevKit:

    python -m pip install -e .

## Usage

Display project information:

    devkit summary .

Find pending tasks:

    devkit todos .

Find large files:

    devkit large-files . --min-size 1

## Project Goals

Our goal is to create accessible, reliable, and useful tools that simplify everyday development tasks.

## Privacy

DevKit runs locally and does not upload project files or source code to external servers.

## Contributing

Contributions, suggestions, and feedback are welcome!

## License

MIT License.
