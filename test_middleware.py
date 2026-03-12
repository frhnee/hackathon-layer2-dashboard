import time
import random
from middleware import packet_queue, run_sniffer_in_background, get_live_dataframe

# ---------------------------------------------------------
# 1. THE PROTOCOL ARCHITECT SIMULATION (Backend)
# ---------------------------------------------------------
def dummy_architect_sniff_function():
    """Simulates the Architect's Scapy sniff() function catching packets."""
    mac_addresses = ["00:1A:2B:3C:4D:5E", "AA:BB:CC:DD:EE:FF", "11:22:33:44:55:66"]
    payloads = ["Command: exfiltrate_data", "Status: active", "Ping from rogue node", "Data chunk 1/5"]

    while True:
        # Simulate waiting for a covert Layer 2 packet (1 to 3 seconds)
        time.sleep(random.uniform(1, 3))
        
        # Simulate the Architect extracting the data
        fake_packet = {
            "Timestamp": time.strftime("%H:%M:%S"),
            "Source MAC": random.choice(mac_addresses),
            "Payload": random.choice(payloads)
        }
        
        # They push to YOUR queue (This is the handshake point!)
        packet_queue.append(fake_packet)
        print(f"\n[Architect Thread] 🚨 Caught 0x88B5 packet: {fake_packet['Payload']}")

# ---------------------------------------------------------
# 2. YOUR CONCURRENCY TEST & UI SIMULATION (Frontend)
# ---------------------------------------------------------
if __name__ == "__main__":
    # You take the Architect's function and push it to the background daemon thread
    run_sniffer_in_background(dummy_architect_sniff_function)

    # Simulate what your UI teammate will do on the Main Thread
    print("\nUI Simulation Started. Polling your state manager every 4 seconds...\n")
    try:
        while True:
            # Your teammate calls this to get the clean data for her Plotly charts
            df = get_live_dataframe()
            print("--- Current Pandas DataFrame (What the Streamlit UI sees) ---")
            print(df)
            print("-----------------------------------------------------------\n")
            
            # Wait 4 seconds before the "UI" refreshes again
            time.sleep(4)
            
    except KeyboardInterrupt:
        print("\n🛑 Test stopped by user.")

