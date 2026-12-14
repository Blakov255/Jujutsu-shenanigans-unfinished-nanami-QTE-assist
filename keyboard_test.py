from pynput import keyboard
from playsound import playsound

def on_press(key):
    print(f"Detected: {key}")

    if key == keyboard.KeyCode.from_char('r'):
        print("R detected! Playing sound...")
        playsound("parry.ogg")

listener = keyboard.Listener(on_press=on_press)
listener.start()
listener.join()
