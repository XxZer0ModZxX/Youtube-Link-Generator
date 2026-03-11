Description:
- This Python script automatically searches for a curated list of ~200 tracks on YouTube and generates permanent watch URLs. 
- The output is saved in youtube_links.txt for easy playlist creation or reference.

Functionality:
- For each track in the list, the script:
- Searches YouTube using yt-dlp for the top 10 video results.
- Filters out live streams and videos longer than 10 minutes.
- Compares the track name to the video title to ensure a close match.
- Selects the best matching video based on title similarity and duration.
- Generates permanent YouTube watch URLs (not temporary streaming links).
- Saves all collected links to youtube_links.txt (one URL per line).

Accuracy: (~90% under normal conditions)
- Typical issues: Rare mismatches if only live or incorrectly labeled videos exist

Installation:
- Install Python 3.10+
- Download and install Python from https://www.python.org/downloads/

* Make sure to check “Add Python to PATH” during installation.

Install dependencies:
(Open CMD or PowerShell and run)

pip install yt-dlp google-api-python-client

Notes:
- The script uses yt-dlp for searching and fetching video info.
- Maximum video duration: 10 minutes (configurable in the script).
- Live streams are automatically skipped.
- Only tracks with titles closely matching the original track name are included.
