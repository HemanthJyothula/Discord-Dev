"""Fetch safe-for-work Reddit memes from the public Meme_Api service."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any
from urllib.parse import urlparse

import aiohttp
import discord
from discord import app_commands
from discord.ext import commands


MEME_API_URL = "https://meme-api.com/gimme"
REQUEST_TIMEOUT_SECONDS = 10
SAFE_MEME_ATTEMPTS = 3
USER_AGENT = "TrueBlueDiscordBot/0.1 (+https://github.com/HemanthJyothula/Discord-Dev)"


class MemeAPIError(RuntimeError):
    """Raised when Meme_Api cannot provide a displayable meme."""


@dataclass(frozen=True)
class Meme:
    """The subset of a Meme_Api response needed for a Discord embed."""

    title: str
    image_url: str
    post_url: str
    subreddit: str
    author: str
    upvotes: int


def is_http_url(value: object) -> bool:
    """Return whether a value is an absolute HTTP(S) URL."""
    if not isinstance(value, str):
        return False
    parsed = urlparse(value)
    return parsed.scheme in {"http", "https"} and bool(parsed.netloc)


def parse_meme(payload: object) -> Meme:
    """Validate a Meme_Api response and reject NSFW or incomplete posts."""
    if not isinstance(payload, dict) or payload.get("nsfw") is True:
        raise MemeAPIError("The API response did not contain a safe meme.")

    image_url = payload.get("url")
    post_url = payload.get("postLink")
    if not is_http_url(image_url) or not is_http_url(post_url):
        raise MemeAPIError("The API response did not contain valid links.")

    title = str(payload.get("title", "Untitled meme"))[:256]
    subreddit = str(payload.get("subreddit", "unknown"))[:100]
    author = str(payload.get("author", "unknown"))[:100]
    upvotes = payload.get("ups", 0)
    if not isinstance(upvotes, int):
        upvotes = 0

    return Meme(title, image_url, post_url, subreddit, author, upvotes)


class MemeCog(commands.Cog):
    """Slash commands for random Reddit memes."""

    def __init__(self, bot: commands.Bot) -> None:
        self.bot = bot

    async def fetch_meme(self) -> Meme:
        """Fetch a non-NSFW meme, retrying if the service returns one."""
        timeout = aiohttp.ClientTimeout(total=REQUEST_TIMEOUT_SECONDS)
        headers = {"User-Agent": USER_AGENT}

        async with aiohttp.ClientSession(timeout=timeout, headers=headers) as session:
            for _ in range(SAFE_MEME_ATTEMPTS):
                async with session.get(MEME_API_URL) as response:
                    if response.status != 200:
                        raise MemeAPIError(f"Meme_Api returned HTTP {response.status}.")
                    payload: Any = await response.json(content_type=None)

                try:
                    return parse_meme(payload)
                except MemeAPIError:
                    continue

        raise MemeAPIError("Meme_Api did not return a safe meme after several attempts.")

    @app_commands.command(name="meme", description="Fetch a random Reddit meme")
    @app_commands.checks.cooldown(1, 5.0)
    async def meme(self, interaction: discord.Interaction) -> None:
        await interaction.response.defer(thinking=True)

        try:
            meme = await self.fetch_meme()
        except (aiohttp.ClientError, TimeoutError, MemeAPIError):
            await interaction.followup.send(
                "I couldn't fetch a meme right now. Please try again in a moment.",
                ephemeral=True,
            )
            return

        embed = discord.Embed(title=meme.title, url=meme.post_url, colour=discord.Colour.blurple())
        embed.set_image(url=meme.image_url)
        embed.set_footer(
            text=f"r/{meme.subreddit} • u/{meme.author} • {meme.upvotes:,} upvotes"
        )
        await interaction.followup.send(embed=embed)

    @meme.error
    async def meme_error(
        self,
        interaction: discord.Interaction,
        error: app_commands.AppCommandError,
    ) -> None:
        if isinstance(error, app_commands.CommandOnCooldown):
            await interaction.response.send_message(
                f"Please wait {error.retry_after:.1f} seconds before requesting another meme.",
                ephemeral=True,
            )
            return
        raise error


async def setup(bot: commands.Bot) -> None:
    """Register this cog with the bot."""
    await bot.add_cog(MemeCog(bot))
