import json
import requests

with open("vlcJson.json", 'r', encoding = 'utf8') as f:
    learning = json.load(f)

with open("vlcList.m3u", "w", encoding = 'utf8') as f:
    f.write("#EXTM3U\n#PLAYLIST:AMQ Learning\n\n#EXTVLCOPT:start-time=0\n")
    with requests.Session() as session:
        for song in learning:
            try:
                url = f"https://nawdist.animemusicquiz.com/{song["audio"]}"
                response = session.head(url, timeout=5.0)
                status = response.status_code
                if not 200 <= status < 300:
                    url = f"https://nawdist.animemusicquiz.com/{song["video480"]}"
                    response = session.head(url, timeout=5.0)
                    status = response.status_code
                    if not 200 <= status < 300:
                        url = f"https://nawdist.animemusicquiz.com/{song["video720"]}"
                        response = session.head(url, timeout=5.0)
                        status = response.status_code
            except requests.exceptions.RequestException as exc:
                print(f"networkError: {song["songName"]} from {song["animeEnglishName"]} by {song["songArtist"]}")
                continue
            if not 200 <= status < 300:
                print(f"errorCode: {status}, {song["songName"]} from {song["animeEnglishName"]} by {song["songArtist"]}")
                continue
            f.write(f"#EXTINF:-1,{song["animeEnglishName"].replace(",","‚").replace("-","–")} - {song["songName"]}__by__{song["songArtist"]}\n")
            f.write(f"{url}\n\n")
