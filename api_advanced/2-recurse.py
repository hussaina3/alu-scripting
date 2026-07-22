#!/usr/bin/python3
"""
2-recurse
Module that recursively queries the Reddit API to collect the
titles of all hot articles for a given subreddit.
"""
import requests


def recurse(subreddit, hot_list=[], after="", first_call=True):
    """
    Recursively query the Reddit API and return a list of titles of
    all hot articles for a given subreddit.

    Args:
        subreddit (str): The name of the subreddit to query.
        hot_list (list): Accumulator list of titles collected so far.
        after (str): Pagination token for the next page of results.
        first_call (bool): Tracks whether this is the initial call,
            so hot_list can start fresh even though it is a mutable
            default argument.

    Returns:
        list: All hot post titles, or None if the subreddit is
        invalid or has no results.
    """
    if first_call:
        hot_list = []

    url = "https://www.reddit.com/r/{}/hot.json".format(subreddit)
    headers = {
        "User-Agent": "alu-scripting:api.advanced:v1.0 (by /u/hussaina3)"
    }
    params = {"limit": 100, "after": after}

    response = requests.get(url, headers=headers, params=params,
                            allow_redirects=False)

    if response.status_code != 200:
        return None

    try:
        data = response.json().get("data", {})
    except ValueError:
        return None

    children = data.get("children", [])
    if not children and first_call:
        return None

    for post in children:
        hot_list.append(post.get("data", {}).get("title"))

    next_after = data.get("after")
    if next_after:
        return recurse(subreddit, hot_list, next_after, False)

    return hot_list
