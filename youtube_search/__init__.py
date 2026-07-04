import requests
import urllib.parse
import json


class YoutubeSearch:
    def __init__(self, search_terms: str, max_results=None, sort_by='relevance'):
        self.search_terms = search_terms
        self.max_results = max_results
        self.sort_by = sort_by  # 'relevance', 'upload_date', 'view_count', 'rating'
        self.videos = self._search()

    def _search(self):
        try:
            import yt_dlp
        except ImportError:
            raise ImportError("yt-dlp is required. Please install it using 'pip install yt-dlp'.")

        limit = self.max_results if self.max_results is not None else 10
        # sort_by affects the query slightly, but ytsearch handles default relevance.
        # yt-dlp has 'ytsearchdate' for upload date.
        prefix = 'ytsearchdate' if self.sort_by == 'upload_date' else 'ytsearch'
        query = f"{prefix}{limit}:{self.search_terms}"

        ydl_opts = {
            'quiet': True,
            'extract_flat': True,
            'skip_download': True,
            'no_warnings': True,
            'ignoreerrors': True,
        }

        results = []
        try:
            with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                info = ydl.extract_info(query, download=False)
                if info and 'entries' in info:
                    for entry in info['entries']:
                        if not entry:
                            continue
                        res = {
                            "id": entry.get("id"),
                            "thumbnails": [t.get("url") for t in entry.get("thumbnails", [])] if entry.get("thumbnails") else [],
                            "title": entry.get("title"),
                            "long_desc": entry.get("description"),
                            "channel": entry.get("uploader"),
                            "duration": entry.get("duration"),  # It's an int in seconds, wait, original returned string like "4:31"
                            "views": entry.get("view_count"),
                            "publish_time": entry.get("upload_date"),
                            "url_suffix": f"/watch?v={entry.get('id')}" if entry.get('id') else None
                        }
                        # Format duration to string if possible, to match old output
                        if res["duration"] and isinstance(res["duration"], (int, float)):
                            m, s = divmod(int(res["duration"]), 60)
                            res["duration"] = f"{m}:{s:02d}"
                        
                        results.append(res)
        except Exception as e:
            print(f"Error in YoutubeSearch: {e}")

        return results

    def to_dict(self, clear_cache=True):
        result = self.videos
        if clear_cache:
            self.videos = ""
        return result

    def to_json(self, clear_cache=True):
        result = json.dumps({"videos": self.videos})
        if clear_cache:
            self.videos = ""
        return result
