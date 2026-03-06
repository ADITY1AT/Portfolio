import urllib.request
import json
import ssl

try:
    ctx = ssl.create_default_context()
    ctx.check_hostname = False
    ctx.verify_mode = ssl.CERT_NONE
    res = urllib.request.urlopen("https://leetcode-stats-api.herokuapp.com/AdiitYA12_1", context=ctx)
    data = json.loads(res.read())
    print("API SUCCESS:", data.get("status"))
    print("TOTAL:", data.get("totalSolved"))
except Exception as e:
    print("API ERROR:", e)
