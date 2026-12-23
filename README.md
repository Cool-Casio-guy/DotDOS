# DotDOS

Nếu là người dùng Tiếng Việt, hãy xem [README_vi](./README_vi.md)

**A small operating system simulation written in Python.**

DotDOS is an experimental operating system simulation project developed in Python. It features a command-line interface (DotCMD) and a custom virtual filesystem (DotFS) based on JSON.

The project started as a spontaneous experiment during exam week on December 9, 2026.

## Features

- [x] Basic command-line interface (DotCMD)
- [x] Virtual disk using JSON
- [x] Disk reading and writing
- [x] Create files
- [x] Create directories
- [x] List files and directories
- [x] Delete files and directories
- [ ] File editing
- [ ] File and directory renaming
- [ ] Directory navigation
- [ ] Multiple disk management

*Features marked as completed represent the current implementation and may still have limitations.*

## Requirements

- Python 3.6 or newer version

## Getting Started

Clone the repository:

```bash
git clone https://github.com/Cool-Casio-guy/DotDOS.git
cd DotDOS
```

Run DotDOS:

```bash
python main.py
```

## Available Commands

| Command | Description |
|---|---|
| `HELP` | Display available commands |
| `LIST` | List files and directories |
| `LIST -d` | List directories |
| `LIST -f` | List files |
| `NEWDIR <name>` | Create a directory |
| `CREATE <name>` | Create a text file |
| `VER` | Display version information |

## Version

**v0.0.1**

This project is experimental and under active development. Features, APIs and file formats may change.

## License

This project is licensed under the MIT License. See [LICENSE](LICENSE) for details.

---

Created by **Khôi Béo** with a small assistance of ChatGPT and Github Copilot Inline Suggestion.