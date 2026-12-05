import random
import time

pairs = ["EUR/USD", "GBP/USD", "USD/JPY", "AUD/USD", "EUR/GBP"]

print("Quotex Bot started...")

while True:
    pair = random.choice(pairs)
    signal = random.choice(["UP 🟢", "DOWN 🔴"])
    print(f"Signal: {pair} -> {signal}")
    time.sleep(60)
