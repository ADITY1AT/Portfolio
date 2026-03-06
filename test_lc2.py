import urllib.request
import json
import ssl

apis = [
    "https://alfa-leetcode-api.onrender.com/AdiitYA12_1",
    "https://leetcode-api-faisalshohag.vercel.app/AdiitYA12_1"
]

ctx = ssl.create_default_context()
ctx.check_hostname = False
ctx.verify_mode = ssl.CERT_NONE

for api in apis:
    try:
        res = urllib.request.urlopen(api, context=ctx)
        data = json.loads(res.read())
        print(f"SUCCESS {api}:", data.get("totalSolved"))
    except Exception as e:
        print(f"ERROR {api}:", e)
