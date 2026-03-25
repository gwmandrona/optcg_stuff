import discord
from discord import app_commands
import requests
import os

# Bot setup
intents = discord.Intents.default()
intents.message_content = True  # If needed for prefix commands, but using slash
intents.guilds = True
intents.members = False  # set True only if you explicitly need member info
intents.presences = False

bot = discord.Client(intents=intents)
tree = app_commands.CommandTree(bot)

# Available fields for the card command
CARD_FIELDS = [
    'market_price',
    'card_text',
    'sub_types',
    'card_name',
    'card_type',
    'rarity',
    'card_color',
    'card_power',
    'inventory_price',
    'set_name',
    'life',
    'card_cost',
    'attribute',
    'card_image_id'
]

def get_card_info(card_number):
    """
    Fetches card information from the OPTCG API.
    Returns the first card variant.
    """
    url = f'https://optcgapi.com/api/sets/card/{card_number}'
    try:
        response = requests.get(url)
        response.raise_for_status()
        data = response.json()
        if isinstance(data, list) and data:
            return data[0]
        return data
    except requests.RequestException as e:
        return None

@tree.command(name="card", description="Get information about an OPTCG card")
@app_commands.describe(card_number="The card number (e.g., OP12-040)", field="Specific field to retrieve (optional)")
@app_commands.choices(field=[
    app_commands.Choice(name="Market Price", value="market_price"),
    app_commands.Choice(name="Card Text", value="card_text"),
    app_commands.Choice(name="Sub Types", value="sub_types"),
    app_commands.Choice(name="Card Name", value="card_name"),
    app_commands.Choice(name="Card Type", value="card_type"),
    app_commands.Choice(name="Rarity", value="rarity"),
    app_commands.Choice(name="Card Color", value="card_color"),
    app_commands.Choice(name="Card Power", value="card_power"),
    app_commands.Choice(name="Inventory Price", value="inventory_price"),
    app_commands.Choice(name="Set Name", value="set_name"),
    app_commands.Choice(name="Life", value="life"),
    app_commands.Choice(name="Card Cost", value="card_cost"),
    app_commands.Choice(name="Attribute", value="attribute"),
    app_commands.Choice(name="Card Image ID", value="card_image_id"),
])
async def card_command(interaction: discord.Interaction, card_number: str, field: str = None):
    await interaction.response.defer()  # Defer response since API call might take time

    info = get_card_info(card_number)
    if not info:
        await interaction.followup.send(f"Sorry, I couldn't find information for card {card_number}.")
        return

    if field:
        if field in info:
            value = info[field]
            if value is None:
                value = "N/A"
            await interaction.followup.send(f"**{field.replace('_', ' ').title()}:** {value}")
        else:
            await interaction.followup.send(f"Field '{field}' not found for this card.")
    else:
        # Show all available fields
        embed = discord.Embed(title=f"Card Information: {card_number}", color=0x00ff00)
        for key in CARD_FIELDS:
            if key in info:
                value = info[key]
                if value is None:
                    value = "N/A"
                embed.add_field(name=key.replace('_', ' ').title(), value=str(value), inline=True)
        await interaction.followup.send(embed=embed)

@bot.event
async def on_ready():
    await tree.sync()  # Sync slash commands
    print(f'Bot is ready! Logged in as {bot.user}')

# Run the bot
# Set your bot token as an environment variable: export DISCORD_TOKEN=your_token_here
token = os.getenv('DISCORD_TOKEN')
if not token:
    print("Please set the DISCORD_TOKEN environment variable.")
    exit(1)
bot.run(token)