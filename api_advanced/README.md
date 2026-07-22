# api_advanced

Advanced scripting project using the Reddit API. Covers reading API
documentation, handling pagination, parsing JSON, recursive API
calls, and sorting a dictionary by value.

## Files

| File | Description |
| --- | --- |
| `0-subs.py` | `number_of_subscribers(subreddit)` — returns subscriber count, or 0 if invalid. |
| `1-top_ten.py` | `top_ten(subreddit)` — prints the titles of the first 10 hot posts, or `None` if invalid. |
| `2-recurse.py` | `recurse(subreddit, hot_list=[])` — recursively paginates through hot posts and returns all titles as a list, or `None` if invalid. |
| `3-count.py` | `count_words(subreddit, word_list)` — recursively paginates through hot posts and prints a sorted, case-insensitive keyword count. |

## Notes

- No Reddit authentication is required for these endpoints, but a
  custom `User-Agent` header is set on every request to avoid
  rate-limiting / `Too Many Requests` errors.
- All requests are made with `allow_redirects=False`, since invalid
  subreddits redirect to a search page instead of returning a 404.
- Pagination in `2-recurse.py` and `3-count.py` follows the `after`
  token returned by the Reddit API until no more pages remain.

## Usage

```
./0-main.py programming
./1-main.py programming
./2-main.py programming
./3-main.py programming 'python java javascript'
```
