from telemetry.collector import collect_data
from telemetry.parser import parse_telemetry
from telemetry.visualizer import visualize_data

def main():
    print("🚀 Starting SONiC Telemetry System...")
    raw_data = collect_data()
    parsed_data = parse_telemetry(raw_data)
    visualize_data(parsed_data)
    print("✅ Telemetry run complete. Check the 'data/' folder.")

if __name__ == "__main__":
    main()