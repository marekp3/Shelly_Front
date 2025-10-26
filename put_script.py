
import requests

# 🔧 Ustawienia
DEVICE_IP = "192.168.0.5"  # ← wpisz IP Twojego Shelly
SCRIPT_ID = 1                # ← ID skryptu na urządzeniu
SCRIPT_FILE = "main.mjs"     # ← lokalny plik skryptu

# 📄 Wczytaj zawartość pliku
with open(SCRIPT_FILE, "r") as f:
    script_code = f.read()

# 📡 Przygotuj dane RPC
rpc_payload = {
    "id": 1,
    "method": "Script.PutCode",
    "params": {
        "id": SCRIPT_ID,
        "code": script_code,
        "append": False
    }
}

# 🚀 Wyślij żądanie do urządzenia
url = f"http://{DEVICE_IP}/rpc"
response = requests.post(url, json=rpc_payload)

# ✅ Wynik
if response.ok:
    print("✅ Skrypt został pomyślnie przesłany do urządzenia.")
    print("📨 Odpowiedź Shelly:", response.json())
else:
    print("❌ Błąd podczas przesyłania skryptu:", response.status_code)
    print(response.text)
