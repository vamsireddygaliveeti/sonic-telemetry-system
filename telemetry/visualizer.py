import matplotlib.pyplot as plt

def visualize_data(parsed_data):
    print("📈 Creating chart...")
    metrics = list(parsed_data.keys())
    values = list(parsed_data.values())
    plt.bar(metrics, values)
    plt.title("SONiC Switch Telemetry Summary")
    plt.ylabel("Values")
    plt.savefig("data/telemetry_summary.png")
    plt.show()