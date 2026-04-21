import json
import urllib.request
import time

url = "https://zerowastekitchen-backend.vercel.app/ai/proxy"
payload = {
    "prompt": "I want to cook \"Chicken Curry\" for 4 people. Based on common kitchen staples, provide exact measurements for a zero-waste result. Return ONLY a JSON object with keys: tip (string, a 1-sentence tip), ingredients (array of {name, amount})."
}
data = json.dumps(payload).encode('utf-8')
req = urllib.request.Request(url, data=data, headers={'Content-Type': 'application/json'})
try:
    start = time.time()
    response = urllib.request.urlopen(req)
    end = time.time()
    print(f"Success in {end-start} seconds:")
    resp_text = response.read().decode('utf-8')
    with open("output_portion.txt", "w") as f:
        f.write(resp_text)
except Exception as e:
    print("Failed")
    print(e)
    if hasattr(e, 'read'):
        print(e.read().decode('utf-8'))
