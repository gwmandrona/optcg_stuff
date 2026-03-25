import discord
from discord import app_commands
from discord.ui import View, Select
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

CARD_FIELDS = [
    ("Market Price", "market_price"),
    ("Card Text", "card_text"),
    ("Sub Types", "sub_types"),
    ("Card Name", "card_name"),
    ("Card Type", "card_type"),
    ("Rarity", "rarity"),
    ("Card Color", "card_color"),
    ("Card Power", "card_power"),
    ("Inventory Price", "inventory_price"),
    ("Set Name", "set_name"),
    ("Life", "life"),
    ("Card Cost", "card_cost"),
    ("Attribute", "attribute"),
    ("Card Image ID", "card_image_id"),
]

def get_card_info(card_number):
    url = f"https://optcgapi.com/api/sets/card/{card_number}"
    try:
        response = requests.get(url)
        response.raise_for_status()
        data = response.json()
        if isinstance(data, list) and data:
            return data[0]
        return data
    except requests.RequestException:
        return None

class CardFieldSelect(Select):
    def __init__(self, card_number, card_info):
        # Add an 'All Information' option plus each specific field option
        options = [
            discord.SelectOption(label="All Information", value="all")
        ] + [
            discord.SelectOption(label=label, value=value)
            for label, value in CARD_FIELDS
        ]
        super().__init__(placeholder="Choose a field", min_values=1, max_values=1, options=options)
        self.card_number = card_number
        self.card_info = card_info

    async def callback(self, interaction: discord.Interaction):
        field = self.values[0]

        if field == "all":
            # Send an embed with all main fields and card image (if available)
            embed = discord.Embed(title=f"Card Information: {self.card_number}", color=0x00ff00)
            for key, field_key in CARD_FIELDS:
                value = self.card_info.get(field_key, "N/A")
                if value is None:
                    value = "N/A"
                embed.add_field(name=key, value=str(value), inline=False)

            card_image_url = self.card_info.get('card_image')
            if card_image_url:
                embed.set_image(url=card_image_url)

            await interaction.response.edit_message(content=None, embed=embed, view=None)
            return

        val = self.card_info.get(field, "N/A")
        if val is None:
            val = "N/A"

        await interaction.response.edit_message(
            content=f"**{self.card_number}** - **{field.replace('_',' ').title()}**:\n{val}",
            view=None
        )

class CardFieldView(View):
    def __init__(self, card_number, card_info):
        super().__init__(timeout=120)
        self.add_item(CardFieldSelect(card_number, card_info))

@tree.command(name="card", description="Get OPTCG card info")
@app_commands.describe(card_number="Card number (OP12-040 etc)")
async def card_command(interaction: discord.Interaction, card_number: str):
    await interaction.response.defer()
    info = get_card_info(card_number)
    if not info:
        await interaction.followup.send(f"Could not find card {card_number}.")
        return

    short = f"Card: **{info.get('card_name', 'Unknown')}**\nChoose field to view in dropdown below."
    view = CardFieldView(card_number, info)
    await interaction.followup.send(content=short, view=view)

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