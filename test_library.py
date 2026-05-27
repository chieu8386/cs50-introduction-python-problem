import json
import sys
import requests

response = requests.get (
    "https://phongvu.vn/c/may-in"  + sys.argv[1]
)

print(response)
#print(json.dumps(response.json(), indent=2))

#o = response.json()

#for  in  :
 #   print()