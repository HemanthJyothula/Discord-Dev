# TrueBlue

A modular Discord bot built with Python and `discord.py`. Commands are grouped into
reloadable cogs so new functionality can be added without growing the application
entry point.

## Project layout

```text
TrueBlue/
├── bot/
│   ├── .env.example       # Copy to .env and add local credentials
│   ├── main.py            # Bot setup and cog discovery
│   └── cogs/              # Command modules
├── tests/                 # Automated checks
└── pyproject.toml         # Dependencies and tool configuration
```

## Setup

Requires Python 3.10 or newer.

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -e ".[dev]"
Copy-Item bot\.env.example bot\.env
```

Set `DISCORD_TOKEN` in `bot/.env`, then start the bot from the repository root:

```powershell
python -m bot.main
```

## Development

Add each feature as a module in `bot/cogs/`; cog modules are discovered and loaded
automatically at startup. Run the checks with:

```powershell
python -m pytest
python -m ruff check .
```

Never commit `bot/.env` or a Discord token.

## Meme command

`/meme` fetches a random safe-for-work Reddit meme from the third-party
[Meme_Api](https://github.com/D3vd/Meme_Api). The service does not require an API key.
