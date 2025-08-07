# Lyrics Animator

A Python terminal application that displays song lyrics with typewriter-style character animation and colorful terminal output.

## Features

- Character-by-character typewriter animation effect
- Customizable typing speed for each line
- Colorful terminal output using Rich library
- Configurable delays between lines
- Smooth terminal display with proper buffering

## Requirements

- Python 3.6+
- Rich library for terminal formatting and colors

## Installation

1. Clone this repository:
```bash
git clone https://github.com/Flamme-VRM/Lyrics_Animator.git
cd Lyrics_Animator
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

## Usage

Run the script to see the animated lyrics:

```bash
python Lyrics_animator.py
```

The script will display lyrics with a character-by-character typewriter animation in pale turquoise color.

## Project Structure

```
Lyrics_Animator/
├── Lyrics_animator.py    # Main script with animation logic
├── README.md            # Project documentation
└── requirements.txt     # Python dependencies
```

## Customization

You can modify the animation in `Lyrics_animator.py`:

- **lyrics**: List of tuples containing (text, character_delay)
- **delays**: List of delays between lines
- **Color**: Change `pale_turquoise3` to any Rich color name
- **Character delay**: Adjust the second value in lyrics tuples for typing speed

## How it works

1. Each character is printed individually with a specified delay
2. Rich library provides color formatting and terminal control
3. Line delays create natural pauses between verses
4. Output is flushed for smooth real-time display

## License

This project is open source and available under the MIT License.