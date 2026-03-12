import threading
import pandas as pd
from collections import deque

# ---------------------------------------------------------
# YOUR DOMAIN: THREAD CONCURRENCY & STATE MANAGEMENT
# ---------------------------------------------------------

# 1. The Thread-Safe Memory Queue
# This holds the intercepted payloads safely so the UI can read them without crashing.
packet_queue = deque(maxlen=100)

# 2. Data State Management (For your UI Teammate)
def get_live_dataframe():
    """
    Your teammate will import and call this function in her Streamlit app.
    It structures the raw packets into a clean Pandas DataFrame for her Plotly charts.
    """
    if len(packet_queue) == 0:
        # Give her an empty table with the correct headers if no packets have arrived
        return pd.DataFrame(columns=["Timestamp", "Source MAC", "Payload"])
    
    # Convert the populated queue into a DataFrame
    return pd.DataFrame(list(packet_queue))

# 3. Thread Concurrency Management (For the Protocol Architect)
def run_sniffer_in_background(architect_sniff_function):
    """
    You will pass the Architect's blocking Scapy function into this wrapper.
    It pushes their network listener onto a background daemon thread so it 
    doesn't freeze the frontend.
    """
    print("🚀 Initializing background thread for Layer 2 sniffer...")
    
    sniffer_thread = threading.Thread(target=architect_sniff_function, daemon=True)
    sniffer_thread.start()
    
    return sniffer_thread


