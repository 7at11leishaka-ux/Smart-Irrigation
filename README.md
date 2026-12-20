# 🌱 Smart Irrigation Monitor

A lightweight Python desktop GUI application built with **Tkinter** for real-time soil moisture monitoring, crop-specific threshold management, and automated water pump control.

## ✨ Features
- **Crop-Specific Moisture Targets:** Supports built-in profiles for **Tomato** (`45%`), **Paddy** (`65%`), **Ragi** (`30%`), and **Sugarcane** (`55%`).
- **Real-Time Sensor Simulation:** Models realistic soil drying cycles and moisture recovery when watering is active, designed to be easily swapped with live hardware serial input (`pyserial`).
- **Automated & Manual Pump Modes:** Switch seamlessly between **Auto Mode** (threshold-based control), **Pump ON**, and **Pump OFF**.
- **Zero External Dependencies:** Built using Python's standard library (`tkinter` and `random`) so it runs immediately on any system.

## 🚀 How to Run
1. Clone this repository or download `irrigation_gui.py`:
   ```bash
git clone https://github.com/7at11leishaka-ux/Smart-Irrigation.git


   ```
2. Run the application:
   ```bash
   python irrigation_gui.py
   ```
