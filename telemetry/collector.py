import json, random, time

def collect_data():
    print("📡 Collecting telemetry data...")
    data = []
    for i in range(5):
        packet = {
            "timestamp": time.strftime("%H:%M:%S"),
            "BGP_updates": random.randint(1, 10),
            "packet_loss": round(random.uniform(0, 0.5), 2),
            "latency_ms": round(random.uniform(1, 50), 2)
        }
        data.append(packet)
        time.sleep(1)

    with open("data/sample_telemetry.json", "w") as f:
        json.dump(data, f, indent=4)
    return data