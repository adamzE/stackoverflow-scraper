import gzip
import json
from urllib.parse import urlencode
from urllib.request import Request, urlopen

# params to filter
params = urlencode({
    "order": "desc",
    "sort": "votes",
    "tagged": "python",
    "site": "stackoverflow", # the api can be used for other stack exchange network sites i think so i put stackoverflow
    "pagesize": 10,
})
api_url = f"https://api.stackexchange.com/2.3/questions?{params}"
request = Request(api_url, headers={"User-Agent": "Mozilla/5.0"})

# responses are in gzip  so this unzips it
with urlopen(request, timeout=15) as response:
  rawbytes = response.read()
  if rawbytes.startswith(b"\x1f\x8b"):
    rawbytes = gzip.decompress(rawbytes)

  payload = json.loads(rawbytes.decode("utf-8"))

for question in payload.get("items", []):
  score = question.get("score", 0)
  title = question.get("title", "Untitled")
  link = question.get("link", "")
  print(f"[{score}] {title} boiii {link}") #btw boiii means "->" i just wanted to add that
