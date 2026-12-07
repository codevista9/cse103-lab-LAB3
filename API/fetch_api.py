import json
import urllib.request

url = "https://jsonplaceholder.typicode.com/users"

try:
    response = urllib.request.urlopen(url, timeout=15)
    data = json.loads(response.read().decode("utf-8"))

    with open("API/api_response.json", "w") as file:
        json.dump(data, file, indent=4)

    print("API request successful!")
    print("Total users fetched:", len(data))
    print("Response saved to API/api_response.json")

except Exception as error:
    print("API request failed:", error)
