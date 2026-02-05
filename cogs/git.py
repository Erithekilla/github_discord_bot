import nextcord
from nextcord import Interaction, SlashOption
from nextcord.ext import commands
import aiohttp

class Git(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @nextcord.slash_command(name="github", description="pega um usuário no github")
    async def github(self, interaction: Interaction, username: str = SlashOption(name="usuario", required=True)):
        await interaction.response.defer()
        url = f"https://api.github.com/users/{username}"

        async with aiohttp.ClientSession() as session:
            async with session.get(url) as response:
                if response.status == 200:
                    data = await response.json()

                    embed = nextcord.Embed(
                        title=f"Perfil: {data['login']}",
                        url=data['html_url']
                    )

                    embed.set_thumbnail(url=data['avatar_url'])
                    bio = data['bio'] if data['bio'] else "Sem bio"
                    embed.add_field(name="Bio", value=bio, inline=False)
                    embed.add_field(name="Repositórios Públicos", value=data['public_repos'], inline=False)
                    
                    await interaction.followup.send(embed=embed)

                elif response.status == 404:
                    await interaction.followup.send("Nenhum usuário encontrado...", ephemeral=True)

def setup(bot):
    bot.add_cog(Git(bot))
