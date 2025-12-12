# Teleslator

A Telegram bot that monitors multiple channels, translates incoming messages to English, and forwards them to a specified user.

## Features

- Monitors multiple Telegram channels simultaneously
- Auto-translates messages to English using Google Translate
- Forwards media (images, videos, etc.) with translated captions
- Includes source channel and timestamp information

## Prerequisites

- Python 3.7+
- Telegram API credentials (API ID and API Hash from [my.telegram.org](https://my.telegram.org))
- Phone number registered with Telegram

## Installation

```bash
pip install telethon deep-translator
```

## Configuration

Edit `main.py` and replace the following:

1. `api_id` - Your Telegram API ID
2. `api_hash` - Your Telegram API Hash
3. `phone_number` - Your phone number
4. `destination_user_id` - Target user ID to receive translated messages
5. `source_channel_links` - List of channels to monitor (optional)

## Usage

```bash
python Teleslator/main.py
```

On first run, you'll be prompted to enter the verification code sent to your Telegram account.

## Note

Respect Telegram's Terms of Service and rate limits when using this bot.