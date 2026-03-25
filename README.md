# OPTCG Discord Bot

A Discord bot that provides One Piece TCG card information using the OPTCG API.

## Features

- `/card` slash command to get card information
- Specify a card number (e.g., OP12-040)
- Optionally choose a specific field (market price, card text, sub types, etc.)
- If no field specified, shows all available information in an embed

## Setup

1. **Create a Discord Application:**
   - Go to [Discord Developer Portal](https://discord.com/developers/applications)
   - Create a new application
   - Go to the "Bot" section
   - Create a bot user
   - Copy the bot token

2. **Invite the Bot to Your Server:**
   - In the Developer Portal, go to "OAuth2" > "URL Generator"
   - Select "bot" scope
   - Select permissions: Send Messages, Use Slash Commands
   - Use the generated URL to invite the bot

3. **Set Environment Variable:**
   ```bash
   export DISCORD_TOKEN=your_bot_token_here
   ```

4. **Install Dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

5. **Run the Bot:**
   ```bash
   python discord_bot.py
   ```

## Usage

In Discord, use the `/card` command:

- `/card card_number:OP12-040` - Shows all information for the card
- `/card card_number:OP12-040 field:Market Price` - Shows only the market price

Available fields:
- Market Price
- Card Text
- Sub Types
- Card Name
- Card Type
- Rarity
- Card Color
- Card Power
- Inventory Price
- Set Name
- Life
- Card Cost
- Attribute
- Card Image ID

## Requirements

- Python 3.8+
- discord.py
- requests