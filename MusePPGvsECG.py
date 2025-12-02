#!/usr/bin/env python3
import time, os, sys, subprocess
from pylsl import StreamInfo, StreamOutlet

def speak(text):
    if sys.platform == 'win32':
        subprocess.run(['powershell', '-Command',
            f'Add-Type -AssemblyName System.Speech; (New-Object System.Speech.Synthesis.SpeechSynthesizer).Speak("{text}")'],
            creationflags=subprocess.CREATE_NO_WINDOW)
    elif sys.platform == 'darwin':
        os.system(f'say "{text}"')
    else:
        os.system(f'espeak "{text}" 2>/dev/null || spd-say "{text}" 2>/dev/null')

info = StreamInfo('Eyes', 'Markers', 1, 0, 'string', 'eyes_markers')
outlet = StreamOutlet(info)
print("LSL stream 'Eyes' created.")

input("\nAre you ready to begin? \nThe Muse is on and the CGX-Aim 2 is on? \nThe Muse, CGX, and 'Eyes' Streams are selected and recording in Lab Recorder? \nThe experiment will start when you hit enter\n")

for marker, phrase, wait in [('closed', 'Close your eyes', 900), ('open', 'Open your eyes', 900), ('done', 'All done', 0)]:
    speak(phrase)
    outlet.push_sample([marker])
    print(f"Sent '{marker}' marker")
    if wait: time.sleep(wait)

print("Experiment complete!")