import tkinter as tk
import time
window = tk.Tk()
MaxHpTimer = 0.63
NinetyHpTimer = 0.56
EightyHpTimer = 0.5
SeventyHpTimer = 0.46
SixtyHpTimer = 0.4
DecrementValue = 0.001
def run_timer(MaxHpTimer, NinetyHpTimer, EightyHpTimer, SeventyHpTimer, SixtyHpTimer, DecrementValue):
  while(MaxHpTimer <=0):
    print("idk")
    labelMax = tk.label(window, MaxHpTimer)
    labelMax.pack()
    MaxHpTimer = MaxHpTimer - DecrementValue
    labelninety = tk.label(window, NinetyHpTimer)
    labelninety.pack()
    NinetyHpTimer = NinetyHpTimer - DecrementValue
    labeleighty = tk.label(window, EightyHpTimer)
    labeleighty.pack()
    EightyHpTimer = EightyHpTimer - DecrementValue
    labelseventy = tk.label(window, SeventyHpTimer)
    labelseventy.pack()
    SeventyHpTimer = SeventHpTimer - DecrementValue
    labelsixty = tk.label(window, SixtyHpTimer)
    labelsixty.pack()
    SixtyHpTimer = SixtyHpTimer - DecrementValue
MaxHpTimer = 0.63
NinetyHpTimer = 0.56
EightyHpTimer = 0.5
SeventyHpTimer = 0.46
SixtyHpTimer = 0.4
DecrementValue = 0.001
window.bind("<Escape>", run_timer)
window.mainloop()
