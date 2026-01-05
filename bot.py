import discord
from discord.ext import tasks
import asyncio
import random
import os  # Ajouté pour les variables d'environnement

class MyClient(discord.Client):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.bump_channel = None
        self.disboard_app_id = 302050872383242240  # ID fixe de Disboard
        self.bump_command = None

    async def on_ready(self):
        print(f'Connecté en tant que {self.user} (ID: {self.user.id})')
        print('Recherche de la commande /bump de Disboard...')
        # Fetch le channel
        self.bump_channel = self.get_channel(channel_id)  # channel_id via env
        if not self.bump_channel:
            print("Salon non trouvé. Vérifiez l'ID.")
            await self.close()
            return
        # Fetch les commands du channel
        commands = await self.bump_channel.application_commands()
        for cmd in commands:
            if cmd.name == 'bump' and cmd.application_id == self.disboard_app_id:
                self.bump_command = cmd
                break
        if not self.bump_command:
            print("Commande /bump de Disboard non trouvée. Assurez-vous que Disboard est dans le serveur et le salon.")
            await self.close()
            return
        print("Commande /bump trouvée ! Début de l'auto-bump.")
        self.auto_bump.start()

    @tasks.loop(seconds=7200)  # Toutes les 2 heures (modifiable)
    async def auto_bump(self):
        try:
            # Invoque la commande
            await self.bump_command(self.bump_channel)
            print("Bump envoyé avec succès !")
        except Exception as e:
            print(f"Erreur lors du bump : {e}")
        # Ajoute un délai aléatoire 0-10 min pour le prochain
        extra_delay = random.randint(0, 600)
        await asyncio.sleep(extra_delay)

# Valeurs via variables d'environnement
token = os.getenv('DISCORD_TOKEN')
guild_id = int(os.getenv('DISCORD_GUILD_ID', '1414331959051681874'))  # Valeur par défaut si pas set
channel_id = int(os.getenv('DISCORD_CHANNEL_ID', '1414332256486686780'))  # Valeur par défaut si pas set

client = MyClient(self_bot=True)
client.run(token)