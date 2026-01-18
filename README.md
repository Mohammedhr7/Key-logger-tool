# Educational Keylogger Project

This is an educational keylogger implementation designed to teach cybersecurity concepts. It demonstrates how input monitoring works for legitimate security research and educational purposes.

## Important Ethical Notice

**This tool is intended for educational purposes only.**

- Use only on systems you own or have explicit permission to test
- Never use to violate privacy laws or capture sensitive information without consent
- Comply with all applicable local, state, and federal laws
- Unauthorized keylogging is illegal in many jurisdictions

## Features

- Logs keystrokes to timestamped files in a `logs` directory
- Distinguishes between alphanumeric and special keys
- Clean exit with ESC key
- Timestamped entries for analysis

## Requirements

- Python 3.x
- pynput library

## Installation

```bash
pip install pynput
```

## Usage

### Method 1: Using Batch Files (Recommended)
- Run `run_keylogger.bat` to start the keylogger
- Choose between basic or advanced keylogger
- Press ESC to stop

### Method 2: Direct Execution
```bash
python keylogger.py
```

The keylogger will create a log file in the `logs` directory and start capturing keystrokes. Press ESC to stop the logger.

## Troubleshooting

If you encounter file access issues:
- Make sure you're running with appropriate permissions
- Check that your antivirus isn't blocking the script
- Try running from an elevated command prompt

## Legal Disclaimer

By using this software, you agree to use it responsibly and in compliance with all applicable laws. The author takes no responsibility for misuse of this code.