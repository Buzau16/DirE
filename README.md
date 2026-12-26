# DirE

A simple wrapper around existing directory enumeration tools, made to make my life easier.

DirE provides an interactive command-line interface that simplifies directory enumeration by automatically detecting installed tools and available wordlists, without having to remember different command-line arguments.

## Features

- Automatic detection of installed enumeration tools.
- Automatic wordlist discovery.
- Interactive tool and wordlist selection.
- Custom wordlist directories.
- Colored terminal output.
- Lightweight, with no external Python dependencies.

## Supported Tools

| Tool | Status |
| --- | --- |
| Gobuster | Supported |
| Feroxbuster | Planned |
| FFUF | Planned |
| Dirsearch | Planned |
| DIRB | Planned |

## Requirements

- Python 3.10 or newer.
- Linux.
- At least one supported enumeration tool installed.

## Installation

Clone the repository:

```bash
git clone https://github.com/Buzau16/DirE.git
cd DirE
```

Run DirE:

```bash
python3 dire.py
```

## Usage

1. Select an installed enumeration tool.
2. Enter the target URL.
3. Enter the wordlists directory.
4. Select a wordlist.
5. Start the enumeration.

## Roadmap

- [x] Automatic tool detection
- [x] Wordlist discovery
- [x] Interactive selection menus
- [x] Gobuster integration
- [ ] Support for multiple enumeration tools
- [ ] Directory path autocompletion
- [ ] Interactive directory navigation
- [ ] Recursive enumeration
- [ ] Command-line arguments
- [ ] Export enumeration results
- [ ] Custom enumeration profiles

## Why DirE?

DirE started as a small personal project to simplify my workflow.

The goal is not to replace existing enumeration tools, but to provide a simple and convenient interface for using them.

## Contributing

Suggestions, bug reports and pull requests are welcome.

## Disclaimer

DirE is intended for educational purposes and authorized security testing only. Do not use this tool against systems without explicit permission.
