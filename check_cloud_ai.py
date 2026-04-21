import json
import urllib.request

url = "https://zerowastekitchen-backend.vercel.app/ai/proxy"
data = json.dumps({"prompt": "Hello!"}).encode('utf-8')
req = urllib.request.Request(url, data=data, headers={'Content-Type': 'application/json'})
try:
    response = urllib.request.urlopen(req)
    print("Success:")
    print(response.read().decode('utf-8'))
except Exception as e:
    print("Failed")
    print(e)
    if hasattr(e, 'read'):
        print(e.read().decode('utf-8'))
