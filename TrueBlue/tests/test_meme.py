"""Tests for validation of third-party meme API responses."""

from bot.cogs.meme import MemeAPIError, parse_meme


def test_parse_meme_accepts_a_safe_response() -> None:
    meme = parse_meme(
        {
            "title": "A safe meme",
            "url": "https://i.redd.it/example.png",
            "postLink": "https://redd.it/example",
            "subreddit": "memes",
            "author": "example_user",
            "ups": 42,
            "nsfw": False,
        }
    )

    assert meme.title == "A safe meme"
    assert meme.upvotes == 42


def test_parse_meme_rejects_nsfw_responses() -> None:
    try:
        parse_meme({"nsfw": True})
    except MemeAPIError:
        pass
    else:
        raise AssertionError("NSFW API responses must be rejected.")
