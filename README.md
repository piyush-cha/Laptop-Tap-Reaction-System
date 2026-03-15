# Laptop Tap Reaction System

A fun Python desktop application that listens to the audio environment (specifically for loud taps or hits on your laptop shell/desk) using your microphone and reacts by playing random sound effects (like memes or voice lines)!

## Features
- Listens for volume spikes that exceed a certain threshold (simulating a "tap").
- Randomly plays an audio file from the designated `audio` directory.
- Features a cooldown timer to prevent sound spamming.
- Non-blocking execution using background audio streams with `sounddevice`.

## Prerequisites

Ensure you have Python installed on your system. You will also need a working microphone connected to your computer.

## Installation

1. **Clone or Download** the project to your local machine.
2. **Navigate** to the project directory:
   ```bash
   cd "Laptop_Tap_Reaction_System"
   ```
3. **Install the required dependencies** using `pip`:
   ```bash
   pip install -r requirements.txt
   ```
   *(This installs `sounddevice`, `numpy`, and `pygame`)*

## Setup

1. The script will automatically create an `audio` folder in the project directory when run for the first time. You can also create it manually.
2. Place your desired sound effect files into the `audio` folder. 
   - Supported extensions: `.mp3`, `.wav`, `.ogg`

## Running the Application

1. Open your terminal or command prompt in the project directory.
2. Run the main script:
   ```bash
   python main.py
   ```
3. Tap your laptop or desk near the microphone to trigger a sound effect!
4. Press `Ctrl+C` in the terminal to stop the application.

## Configuration

You can easily adjust the sensitivity and sound cooldown by editing the variables at the top of `main.py`:

- `THRESHOLD = 15.0`
  Adjust this value based on your microphone's sensitivity and environment noise. 
  - **Lower** value = **More sensitive** (easier to trigger).
  - **Higher** value = **Less sensitive** (harder to trigger, requires a louder tap).
  
- `COOLDOWN = 3.0`
  The minimum number of seconds the script will wait before it's allowed to play another sound.

## Troubleshooting

- **No audio files found**: Make sure you have added `.mp3`, `.wav`, or `.ogg` files to the `audio` directory.
- **PortAudio error**: If you encounter issues with `sounddevice` failing to find an input device, ensure your microphone is enabled and set as the default recording device in your OS settings.
- **Too many triggers / Too few triggers**: Adjust the `THRESHOLD` variable in `main.py`.
