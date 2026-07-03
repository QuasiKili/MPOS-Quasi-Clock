# QuasiClock

A flipclock-style digital clock app for MicroPythonOS.

## Features

- Large flipclock-style time display (HH:MM:SS)
- White cards with black split line in the middle
- Dark background
- Date display at the bottom
- Fullscreen display

## Building

The app is located in `com.quasikili.quasi_clock/`. To regenerate assets:

```bash
python3 generate_assets.py
```

## Installation

The app is installed in MicroPythonOS via symlink at:
`internal_filesystem/apps/com.quasikili.quasi_clock` → `../../../../MPOS-Quasi-Clock`

## License

MIT License - see LICENSE file.