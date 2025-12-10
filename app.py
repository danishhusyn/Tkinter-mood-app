import tkinter as tk
from tkinter import ttk
from tkinter import messagebox

# --- Function to change mood color ---
def set_mood(mood):
    colors = {
        "Happy": "#FFD700",      # Gold
        "Sad": "#1E90FF",        # Dodger Blue
        "Calm": "#98FB98",       # Pale Green
        "Energetic": "#FF4500"   # Orange Red
    }
    color = colors.get(mood, "#FFFFFF")
    root.config(bg=color)
    mood_label.config(text=f"Your mood is: {mood}", bg=color)

# --- Function to update custom color ---
def update_custom_color(*args):
    r = red_slider.get()
    g = green_slider.get()
    b = blue_slider.get()
    color = f"#{r:02x}{g:02x}{b:02x}"
    root.config(bg=color)
    mood_label.config(text=f"Custom Color: {color}", bg=color)

# --- Main Window ---
root = tk.Tk()
root.title("Mood Color Mixer")
root.geometry("500x400")
root.resizable(False, False)

# --- Mood Buttons ---
moods_frame = tk.Frame(root, bg="#EEE")
moods_frame.pack(pady=20)

tk.Label(moods_frame, text="Select Your Mood:", font=("Helvetica", 14)).pack(pady=10)

for mood in ["Happy", "Sad", "Calm", "Energetic"]:
    btn = tk.Button(moods_frame, text=mood, width=12, command=lambda m=mood: set_mood(m))
    btn.pack(side="left", padx=10)

# --- Mood Label ---
mood_label = tk.Label(root, text="Your mood is: None", font=("Helvetica", 16), bg="#FFF")
mood_label.pack(pady=20)

# --- Custom Color Sliders ---
slider_frame = tk.LabelFrame(root, text="Create Your Own Color", padx=10, pady=10)
slider_frame.pack(pady=20)

red_slider = tk.Scale(slider_frame, from_=0, to=255, orient="horizontal", label="Red", command=update_custom_color)
green_slider = tk.Scale(slider_frame, from_=0, to=255, orient="horizontal", label="Green", command=update_custom_color)
blue_slider = tk.Scale(slider_frame, from_=0, to=255, orient="horizontal", label="Blue", command=update_custom_color)

red_slider.pack(fill="x")
green_slider.pack(fill="x")
blue_slider.pack(fill="x")

# --- Fun Message Button ---
def show_message():
    messagebox.showinfo("Mood Message", f"Keep enjoying your {mood_label.cget('text')} vibe!")

msg_btn = tk.Button(root, text="Show Mood Message", command=show_message)
msg_btn.pack(pady=10)

root.mainloop()
