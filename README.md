## 🛰️ SONiC Switch Telemetry System

This is a small project I built on my own using **Python** to simulate how a SONiC network switch collects and analyzes telemetry data.
It tracks things like packet loss, latency, and BGP routing updates — just like how real network monitoring tools work in large cloud systems such as **Microsoft Azure**.

---

### 💡 Project Idea

I wanted to understand how SONiC-based switches send performance data in real time, so I created a telemetry platform that:

* Collects simulated network data
* Calculates average performance metrics
* Displays a visual summary using Python's **Matplotlib**

It helped me learn about **network automation**, **data visualization**, and how **telemetry systems work inside cloud environments**.

---

### ⚙️ What It Does

✅ Simulates SONiC switch telemetry data (BGP, latency, packet loss)
✅ Stores results in JSON format
✅ Automatically calculates averages and generates a summary
✅ Plots a clear bar chart showing network health

---

### 🧱 Folder Structure

```
sonic-telemetry-system/
│
├── main.py                     # Runs the full telemetry workflow
├── requirements.txt             # Python libraries
├── telemetry/
│   ├── collector.py            # Collects SONiC telemetry data
│   ├── parser.py               # Analyzes the collected data
│   └── visualizer.py           # Creates the chart
└── data/
    ├── sample_telemetry.json   # Collected data output
    └── telemetry_summary.png   # Chart showing network summary
```

---

### 🚀 How to Run It

1. Clone this repo

   ```bash
   git clone https://github.com/vamsigaliveetivr/sonic-telemetry-system.git
   cd sonic-telemetry-system
   ```
2. Install dependencies

   ```bash
   pip install -r requirements.txt
   ```
3. Run the program

   ```bash
   python main.py
   ```

You'll see telemetry data being collected in the terminal and a live chart will appear showing the average latency, packet loss, and BGP updates.

---

### 📊 Example Output

**Telemetry Summary Example:**

| Metric          | Description           | Example     |
| --------------- | --------------------- | ----------- |
| avg_latency_ms  | Average network delay | 25.1 ms     |
| avg_packet_loss | Network reliability   | 0.22 %      |
| avg_BGP_updates | Routing activity      | 6.8 updates |

**Chart Output:**
*(Stored as `data/telemetry_summary.png`)*
![Telemetry Chart](data/telemetry_summary.png)

---

### 🧠 What I Learned

* How telemetry systems in SONiC switches collect live data
* How to simulate and visualize network performance using Python
* How to structure a project with reusable modules
* How telemetry helps improve switch diagnostics and network reliability

---

### 👨‍💻 About Me

I'm **Vamsi Reddy Galiveeti**, a software engineer who enjoys building small but real-world inspired projects.
I like working with **Python, C++, cloud networking, and data visualization** — and I built this project to learn and show how SONiC telemetry can be automated.

📧 **[vamsigaliveetivr@gmail.com](mailto:vamsigaliveetivr@gmail.com)**
📍 Dallas, TX
🔗 [LinkedIn](https://www.linkedin.com/in/vamsireddygaliveeti/)

