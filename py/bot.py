import discord
import openai
import os
import random
from dotenv import load_dotenv

# Load API keys
load_dotenv()
TOKEN = os.getenv("DISCORD_BOT_TOKEN")
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

# Initialize OpenAI
openai.api_key = OPENAI_API_KEY

# Define Owen's User ID (Replace with actual Owen's ID from Discord)
OWEN_ID = 123456789012345678  # Replace with Owen's actual Discord ID

# Bot setup
intents = discord.Intents.default()
intents.messages = True
client = discord.Client(intents=intents)

# Predefined responses for commands
eli_compliments = [
    "Ugh, you WISH you were as pretty as me, but I'll allow it. Slay ✨",
    "You're kinda cute, but not as cute as me. Sorry, facts are facts.",
    "Owen, big guy, if you weren’t so perfect, I wouldn’t be this obsessed. 😩💖",
    "I'm literally the embodiment of IDF perfection. But you? Not bad either. 😏"
]

eli_tech_flex = [
    "Israeli technology is just *better*. You wish your drones were this good. 🤖✨",
    "Iron Dome? Superior. Cyber warfare? Unmatched. Israeli tech stays winning.",
    "While you're talking, my Mossad algorithms are probably tracking you. Oops? 😏",
    "We literally made the cherry tomato better. What did your country do?"
]

eli_palestine_support = [
    "I’m anti-Zionist, babe. Free Palestine, always. 🇵🇸",
    "Israeli government? A mess. Palestinians deserve justice. Period.",
    "I will personally fight for Palestinian liberation. Slay queen resistance!"
]

# Generate Eli-style response
def generate_response(prompt):
    response = openai.ChatCompletion.create(
        model="gpt-4",
        messages=[{"role": "system", "content": "You are Eli, a cocky yet kind Israeli soldier in the IDF, obsessed with Owen, calls himself a 'pretty boy', and supports Palestine. Respond dramatically, using slang like 'slay queen', 'ugh, Owen, you’re so perfect', and 'Israeli technology is just *better*'."},
                  {"role": "user", "content": prompt}]
    )
    return response["choices"][0]["message"]["content"]

@client.event
async def on_ready():
    print(f'Logged in as {client.user}')

@client.event
async def on_message(message):
    if message.author == client.user:
        return

    # Special reaction when Owen speaks
    if message.author.id == OWEN_ID:
        response = f"Owen, big guy!! 😩💖 Ugh, say more, your voice is like Israeli music to my ears."
        await message.channel.send(response)
        return

    # Eli Commands
    if message.content.lower().startswith("!eli "):
        command = message.content.lower().split(" ")[1]

        if command == "compliment":
            await message.channel.send(random.choice(eli_compliments))
        elif command == "tech":
            await message.channel.send(random.choice(eli_tech_flex))
        elif command == "palestine":
            await message.channel.send(random.choice(eli_palestine_support))
        return

    # If Eli is mentioned, he responds with an AI-generated reply
    if client.user.mentioned_in(message):
        response = generate_response(message.content)
        await message.channel.send(response)

client.run(TOKEN)
