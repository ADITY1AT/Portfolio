# Agricultural Fertilizer Distribution Drone

> An autonomous 8-arm drone designed to optimize and automate precision fertilizer distribution across agricultural fields using IoT integration.

---

## 🚀 Problem Statement

Traditional manual fertilizer distribution is highly inefficient, labor-intensive, and inherently uneven. This leads to reduced crop yields, fertilizer runoff, and excessive operational costs for farmers. There is a need for a scalable, automated system that can traverse rugged terrain and distribute dry or liquid fertilizer with exact precision.

---

## 💡 Solution & Architecture

I designed and built a fully functional 8-arm (octocopter) drone capable of carrying and distributing fertilizer pods.

**Key Technical Decisions:**
- **Central Controller (Raspberry Pi):** Chosen as the main flight computer to handle complex path-planning algorithms, camera vision processing, and telemetry communication. It provides the computational overhead needed for future ML integrations.
- **Microcontroller (Arduino):** Used as a dedicated slave device strictly for real-time sensor polling (ultrasonic, barometric) and motor PWM control, ensuring low-latency hardware response.
- **IoT Sensors:** Integrated to capture real-time environmental data (wind speed, altitude, ground proximity), which dynamically adjusts the fertilizer dispensing rate to prevent drift and ensure even coating.

---

## 🛠️ Tech Stack

- **Hardware:** Raspberry Pi 4, Arduino Mega, 8x Brushless Motors, GPS Module, Ultrasonic/LiDAR Sensors
- **Software:** Python (Flight logic & IoT Hub), C++ (Arduino firmware)
- **Networking:** MQTT Protocol over 4G/Wi-Fi telemetry

---

## 📊 Results & Impact

- **Efficiency:** Covered **2x more surface area** in the same timeframe compared to manual labor.
- **Precision:** Achieved a highly even distribution pattern, reducing fertilizer waste by an estimated **18%**.
- **Scalability:** Successful prototype validated the viability of utilizing low-cost consumer hardware for high-impact agricultural automation.

---

## 🔧 Installation & Usage

*(Note: This project requires standard octocopter hardware and a configured Raspberry Pi/Arduino pair)*

```bash
# 1. Clone the repository to the Raspberry Pi onboard computer
git clone https://github.com/ADITY1AT/agricultural_drone
cd agricultural_drone

# 2. Flash the Arduino Firmware
# Open `firmware/motor_control.ino` in the Arduino IDE and upload to the Arduino Mega.

# 3. Install Python dependencies on the Pi
pip install -r requirements.txt 

# 4. Start the telemetry server and flight controller
python main.py --mode autonomous
```

---

## 📸 Screenshots / Demo

> *Add structural CAD renders or flight test videos here.*

---

## 🙋 Author

**Aditya Kumar Parashar**
- GitHub: [https://github.com/ADITY1AT](https://github.com/ADITY1AT)
- LinkedIn: [https://www.linkedin.com/in/aditya-kumar-parashar-631218371/](https://www.linkedin.com/in/aditya-kumar-parashar-631218371/)

---

## 📄 License

This project is open source and available under the [MIT License](LICENSE).
