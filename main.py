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
