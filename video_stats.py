import requests
import json
import os 
from dotenv import load_dotenv

load_dotenv(dotenv_path="./.env")
API_KEY =os.getenv("API_KEY")
#API_KEY = "AIzaSyC2O4B4SxKf7e54jaj7BKTNDe_6NpeU_uk"
CHANNEL_HANDLE = "MrBeast"

def get_playlistID():
    try:
        url = (
            f"https://youtube.googleapis.com/youtube/v3/channels"
            f"?part=contentDetails&forHandle={CHANNEL_HANDLE}&key={API_KEY}"
        )

        response = requests.get(url)
        # print (response)
        response.raise_for_status()

        data = response.json()
        #print(json.dumps(data,indent=4))

        channel_items = data["items"][0]
        channel_playlistsID = channel_items["contentDetails"]["relatedPlaylists"]["uploads"]

        print (channel_playlistsID)
        return channel_playlistsID

    except requests.exceptions.RequestException as e:
        raise e

if __name__ == "__main__":
    get_playlistID()
    #print(get_playlistID())
