# youtube_search

Python function for searching for youtube videos to avoid using their heavily rate-limited API

To avoid using the API, this uses the form on the youtube homepage and scrapes the resulting page.

## Example Usage

For a basic search (and all of the current functionality), you can use the search tool as follows:

```pip install youtube-search```

```python
from youtube_search import YoutubeSearch

# Basic search
results = YoutubeSearch('search terms', max_results=10).to_json()
print(results)
# returns a json string

########################################

results = YoutubeSearch('search terms', max_results=10).to_dict()
print(results)
# returns a dictionary

########################################

# Sort by upload date (useful for finding new songs/videos)
results = YoutubeSearch('search terms', max_results=10, sort_by='upload_date').to_dict()
print(results)

# Available sort options:
# - 'relevance' (default): Most relevant results
# - 'upload_date': Newest videos first
# - 'view_count': Most viewed videos
# - 'rating': Highest rated videos
```
