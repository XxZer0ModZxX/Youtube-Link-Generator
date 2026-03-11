import yt_dlp
from difflib import SequenceMatcher
import time

tracks = [
"PLACE YOUR TRACKS HERE IN A COLUMN, AND KEEP THE DOUBLE QUOTATION MARKS",
]


def similarity(a, b):
    return SequenceMatcher(None, a.lower(), b.lower()).ratio()


def search_video(track):

    with yt_dlp.YoutubeDL({'quiet': True}) as ydl:
        try:
            result = ydl.extract_info(f"ytsearch10:{track}", download=False)
        except Exception:
            return None

        best = None
        best_score = 0

        for entry in result.get('entries', []):

            if not entry:
                continue

            title = entry.get('title', '')
            duration = entry.get('duration') or 0
            is_live = entry.get('is_live', False)

            if is_live or duration > 600:
                continue

            score = SequenceMatcher(None, track.lower(), title.lower()).ratio()

            if score > best_score and score > 0.4:
                best_score = score
                best = entry

        if best:
            return best.get("webpage_url")

    return None


links = []

for track in tracks:

    print("Searching:", track)

    link = search_video(track)

    if link:
        print("Found:", link)
        links.append(link)

    time.sleep(1)


with open("youtube_links.txt", "w", encoding="utf-8") as f:
    for link in links:
        f.write(link + "\n")

print("TXT file created: youtube_links.txt")