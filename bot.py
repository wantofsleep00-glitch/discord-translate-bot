import os
import discord
from discord.ext import commands
from deep_translator import GoogleTranslator

intents = discord.Intents.default()
bot = commands.Bot(command_prefix="!", intents=intents)

@bot.tree.context_menu(name="日本語に翻訳")
async def translate_to_japanese(interaction: discord.Interaction, message: discord.Message):
    if not message.content:
        await interaction.response.send_message("翻訳できるテキストがありませんでした。", ephemeral=True)
        return

    await interaction.response.defer(ephemeral=True)

    try:
        translated_text = GoogleTranslator(source='auto', target='ja').translate(message.content)
        embed = discord.Embed(title="🌐 翻訳結果", description=translated_text, color=discord.Color.blue())
        embed.set_footer(text=f"原文: {message.content[:50]}..." if len(message.content) > 50 else f"原文: {message.content}")
        await interaction.followup.send(embed=embed, ephemeral=True)
    except Exception as e:
        await interaction.followup.send(f"翻訳中にエラーが発生しました: {e}", ephemeral=True)

@bot.event
async def on_ready():
    print(f"ログイン成功: {bot.user.name}")
    try:
        synced = await bot.tree.sync()
        print(f"{len(synced)} 個のコマンドを同期しました！")
    except Exception as e:
        print(f"同期エラー: {e}")

# Koyebの環境変数からトークンを取得（なければ直書きのトークンを使用）
# トークンはコード内に書かず、環境変数 DISCORD_TOKEN から読み込む
token = os.environ.get("DISCORD_TOKEN")

if __name__ == "__main__":
    bot.run(token)