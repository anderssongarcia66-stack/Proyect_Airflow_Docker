import requests
import json

API_KEY = "AIzaSyAX29aUaUY4advSZVpImhCLRAUQ79rQ3VE"
CHANNEL_HANDLE = "MrBeast"




url = f"https://youtube.googleapis.com/youtube/v3/channels?part=contentDetails&forHandle={CHANNEL_HANDLE}&key={API_KEY}"


response = requests.get(url)
print("\n",response)


data = response.json()
print(json.dumps(data, indent=4))


#print(data["items"][0]["contentDetails"]["relatedPlaylists"]["uploads"])

channel_items = data["items"][0]

channel_playlisId = channel_items['contentDetails']['relatedPlaylists']['uploads']

print("\n", channel_playlisId)