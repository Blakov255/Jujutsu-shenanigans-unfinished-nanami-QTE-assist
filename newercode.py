from playsound import playsound
from pynput import keyboard
keyboard = Controller()
keyboard.wait('esc')
playsound("parry.ogg")
