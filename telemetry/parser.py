def parse_telemetry(data):
    print("⚙️ Parsing telemetry data...")
    avg_latency = sum(d["latency_ms"] for d in data)/len(data)
    avg_loss = sum(d["packet_loss"] for d in data)/len(data)
    avg_bgp = sum(d["BGP_updates"] for d in data)/len(data)
    summary = {
        "avg_latency_ms": round(avg_latency,2),
        "avg_packet_loss": round(avg_loss,2),
        "avg_BGP_updates": round(avg_bgp,2)
    }
    print("📊 Summary:", summary)
    return summary