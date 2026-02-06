# Toga-Quart Counter

A counter application featuring both a native desktop GUI (Toga/Beeware) and a
web interface (Quart), served by Hypercorn.

## Project Structure

```
src/
├── counter.py        # Shared thread-safe counter state
├── main.py           # Entry point (runs both interfaces)
├── desktop/          # Beeware/Toga desktop GUI
│   ├── __init__.py
│   └── app.py
└── web/              # Quart web application
    ├── __init__.py
    ├── app.py        # App factory with blueprint registration
    ├── routes/       # Modular route blueprints
    │   ├── __init__.py
    │   └── counter.py
    └── templates/
        └── index.html
```

## Installation

```bash
uv sync
```

## Running

```bash
uv run python -m src.main
```

This starts:

- **Web interface** at http://localhost:5000
- **Desktop GUI** window

Both interfaces share the same counter state.
