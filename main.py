import sounddevice as sd
import numpy as np
import pygame
import os
import random
import time

# Configuration
THRESHOLD = 15.0  # Adjust this value based on microphone sensitivity (Root Mean Square volume)
COOLDOWN = 3.0   # Minimum seconds between playing sounds
AUDIO_DIR = 'audio'

# Initialize Pygame Mixer
pygame.mixer.init()

# Keep track of when we last played a sound to implement cooldown
last_play_time = 0

def play_random_meme_sound():
    global last_play_time
    
    # Check cooldown (and make sure we aren't currently playing something)
    current_time = time.time()
    if current_time - last_play_time < COOLDOWN or pygame.mixer.music.get_busy():
        return
        
    if not os.path.exists(AUDIO_DIR):
        print(f"Directory '{AUDIO_DIR}' not found. Please create it and add mp3/wav files.")
        return
        
    # Get all audio files in the directory
    valid_extensions = ('.mp3', '.wav', '.ogg')
    files = [f for f in os.listdir(AUDIO_DIR) if f.lower().endswith(valid_extensions)]
    
    if not files:
        print(f"No audio files found in '{AUDIO_DIR}'. Please add some!")
        last_play_time = current_time # Delay the next warning
        return
        
    # Pick a random file
    sound_file = random.choice(files)
    sound_path = os.path.join(AUDIO_DIR, sound_file)
    
    try:
        print(f"[TAP DETECTED] Playing meme sound: {sound_file}")
        pygame.mixer.music.load(sound_path)
        pygame.mixer.music.play()
        last_play_time = current_time
    except Exception as e:
        print(f"Error playing sound: {e}")

def audio_callback(indata, frames, time_info, status):
    """This function is called for each audio block from the microphone."""
    if status:
        pass # Ignore overflows for normal usage
    
    # Calculate volume based on the chunk. Taking absolute mean amplitude multiplied for easier thresholding
    volume_norm = np.linalg.norm(indata) * 10
    
    if volume_norm > THRESHOLD:
        play_random_meme_sound()
        
def main():
    print("==================================================")
    print(" Laptop Tap Reaction System - Listening... ")
    print(f" - Current threshold: {THRESHOLD} (Adjust if too sensitive/insensitive)")
    print(f" - Cooldown between sounds: {COOLDOWN}s")
    print(f" - Place your meme sounds (.mp3, .wav) in the '{AUDIO_DIR}' folder.")
    print(" Press Ctrl+C to exit.")
    print("==================================================")
    
    # Try creating the audio directory if it doesn't exist
    os.makedirs(AUDIO_DIR, exist_ok=True)
    
    try:
        # Start the microphone stream
        with sd.InputStream(callback=audio_callback, channels=1, samplerate=48000):
            while True:
                # Keep the main thread alive while listening on the background thread
                time.sleep(0.5)
    except KeyboardInterrupt:
        print("\nStopping...")
    except Exception as e:
        print(f"\n[Error] Failed to read from microphone: {e}")

if __name__ == "__main__":
    main()
