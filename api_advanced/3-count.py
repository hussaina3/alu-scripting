#!/usr/bin/python3
"""
3-count
Module that recursively queries the Reddit API, parses hot article
titles, and prints a sorted count of given keywords.
"""
import requests


def count_words(subreddit, word_list, counts=None, multiplier=None,
                after="", first_call=True):
    """
    Recursively query the Reddit API and print a sorted count of
    how many times each keyword in word_list appears across the
    titles of a subreddit's hot articles.

    Args:
        subreddit (str): The name of the subreddit to query.
        word_list (list): Keywords to count (case-insensitive).
        counts (dict): Accumulator mapping lowercase keyword to
            running match count found in titles.
        multiplier (dict): Maps lowercase keyword to how many times
            it appears in word_list (duplicates count extra).
        after (str): Pagination token for the next page of results.
        first_call (bool): Tracks whether this is the initial call.

    Returns:
        None
    """
    if first_call:
        counts = {}
        multiplier = {}
        for word in word_list:
            key = word.lower()
            multiplier[key] = multiplier.get(key, 0) + 1
            counts[key] = 0

    url = "https://www.reddit.com/r/{}/hot.json".format(subreddit)
    headers = {
        "User-Agent": "alu-scripting:api.advanced:v1.0 (by /u/hussaina3)"
    }
    params = {"limit": 100, "after": after}

    response = requests.get(url, headers=headers, params=params,
                            allow_redirects=False)

    if response.status_code != 200:
        return

    try:
        data = response.json().get("data", {})
    except ValueError:
        return

    children = data.get("children", [])
    if not children and first_call:
        return

    for post in children:
        title = post.get("data", {}).get("title", "")
        for token in title.split():
            token = token.lower()
            if token in counts:
                counts[token] += multiplier[token]

    next_after = data.get("after")
    if next_after:
        return count_words(subreddit, word_list, counts, multiplier,
                           next_after, False)

    sorted_counts = sorted(
        ((word, count) for word, count in counts.items() if count > 0),
        key=lambda item: (-item[1], item[0])
    )

    for word, count in sorted_counts:
        print("{}: {}".format(word, count))
