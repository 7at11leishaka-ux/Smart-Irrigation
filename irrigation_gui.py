import random
import tkinter as tk

# Crop minimum moisture thresholds (%)
CROPS = {"Tomato": 45, "Paddy": 65, "Ragi": 30, "Sugarcane": 55}

moisture = 50
pump_on = False
mode = "AUTO"  # AUTO, ON, or OFF


def update_sensor():
    global moisture, pump_on

    # Simulate realistic soil drying or watering
    if pump_on:
        moisture = min(90, moisture + random.randint(4, 8))
    else:
        moisture = max(15, moisture - random.randint(2, 5))

    target = CROPS[selected_crop.get()]

    # Decide pump state
    if mode == "ON":
        pump_on = True
    elif mode == "OFF":
        pump_on = False
    else:
        pump_on = moisture < target

    # Update GUI labels with big text & dynamic colors
    moisture_label.config(
        text=f"{moisture}%",
        fg="#38bdf8" if moisture >= target else "#fb923c",
    )
    target_label.config(
        text=f"Target for {selected_crop.get()}: {target}%"
    )

    if pump_on:
        pump_label.config(
            text="WATER PUMP: ON (WATERING)",
            bg="#14532d",
            fg="#4ade80",
        )
    else:
        pump_label.config(
            text="WATER PUMP: OFF (IDLE)",
            bg="#450a0a",
            fg="#f87171",
        )

    # Refresh again after 2000 ms (2 seconds)
    root.after(2000, update_sensor)


def set_mode(new_mode):
    global mode
    mode = new_mode
    mode_label.config(text=f"Control Mode: {mode}")


# --- Main Tkinter Window ---
root = tk.Tk()
root.title("Smart Irrigation Monitor")
root.geometry("560x520")
root.config(bg="#0c1710", padx=25, pady=20)

# Colorful Header Banner
header = tk.Label(
    root,
    text="🌱 Smart Irrigation Monitor",
    font=("Segoe UI", 22, "bold"),
    bg="#15803d",
    fg="white",
    pady=12,
)
header.pack(fill="x", pady=(0, 18))

# Crop Dropdown Card
selected_crop = tk.StringVar(value="Tomato")
crop_frame = tk.Frame(
    root,
    bg="#132419",
    padx=15,
    pady=10,
    highlightbackground="#254230",
    highlightthickness=1,
)
crop_frame.pack(fill="x", pady=5)

tk.Label(
    crop_frame,
    text="Select Crop:",
    font=("Segoe UI", 13, "bold"),
    bg="#132419",
    fg="#bbf7d0",
).pack(side="left")

crop_menu = tk.OptionMenu(crop_frame, selected_crop, *CROPS.keys())
crop_menu.config(
    font=("Segoe UI", 12, "bold"),
    bg="#1a3323",
    fg="#fde047",
    activebackground="#15803d",
    activeforeground="white",
    highlightthickness=0,
    bd=0,
    padx=12,
    pady=4,
)
crop_menu["menu"].config(
    font=("Segoe UI", 11),
    bg="#132419",
    fg="white",
)
crop_menu.pack(side="right")

# Big Moisture Display Card
sensor_card = tk.Frame(
    root,
    bg="#132419",
    padx=20,
    pady=16,
    highlightbackground="#254230",
    highlightthickness=1,
)
sensor_card.pack(fill="x", pady=14)

tk.Label(
    sensor_card,
    text="LIVE SOIL MOISTURE",
    font=("Segoe UI", 11, "bold"),
    bg="#132419",
    fg="#a7c0b0",
).pack()

moisture_label = tk.Label(
    sensor_card,
    text="--%",
    font=("Segoe UI", 42, "bold"),
    bg="#132419",
    fg="#38bdf8",
)
moisture_label.pack(pady=4)

target_label = tk.Label(
    sensor_card,
    text="Target: --%",
    font=("Segoe UI", 12, "bold"),
    bg="#132419",
    fg="#fde047",
)
target_label.pack()

# Colorful Pump Status Banner
pump_label = tk.Label(
    root,
    text="WATER PUMP: OFF",
    font=("Segoe UI", 15, "bold"),
    bg="#450a0a",
    fg="#f87171",
    pady=10,
)
pump_label.pack(fill="x", pady=(4, 10))

mode_label = tk.Label(
    root,
    text="Control Mode: AUTO",
    font=("Segoe UI", 12, "bold"),
    bg="#0c1710",
    fg="#bbf7d0",
)
mode_label.pack(pady=(0, 12))

# Colorful Control Buttons
btn_frame = tk.Frame(root, bg="#0c1710")
btn_frame.pack(fill="x")

tk.Button(
    btn_frame,
    text="Auto Mode",
    font=("Segoe UI", 12, "bold"),
    bg="#16a34a",
    fg="white",
    activebackground="#15803d",
    activeforeground="white",
    bd=0,
    pady=10,
    cursor="hand2",
    command=lambda: set_mode("AUTO"),
).pack(side="left", expand=True, fill="x", padx=4)

tk.Button(
    btn_frame,
    text="Pump ON",
    font=("Segoe UI", 12, "bold"),
    bg="#0284c7",
    fg="white",
    activebackground="#0369a1",
    activeforeground="white",
    bd=0,
    pady=10,
    cursor="hand2",
    command=lambda: set_mode("ON"),
).pack(side="left", expand=True, fill="x", padx=4)

tk.Button(
    btn_frame,
    text="Pump OFF",
    font=("Segoe UI", 12, "bold"),
    bg="#dc2626",
    fg="white",
    activebackground="#b91c1c",
    activeforeground="white",
    bd=0,
    pady=10,
    cursor="hand2",
    command=lambda: set_mode("OFF"),
).pack(side="left", expand=True, fill="x", padx=4)

update_sensor()
root.mainloop()
