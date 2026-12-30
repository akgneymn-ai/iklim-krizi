import discord
from discord.ext import commands
import random
import os

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix='$', intents=intents)


@bot.event
async def on_ready():
    print(f'{bot.user} olarak giriş yaptık')


@bot.command()
async def hello(ctx):
    await ctx.send(
        f'Merhaba! Ben {bot.user}, bir Discord sohbet botuyum!'
    )


@bot.command()
async def heh(ctx, count_heh=5):
    await ctx.send("he" * count_heh)


@bot.command()
async def nasilsin(ctx):
    await ctx.send(
        "Ben bir sohbet botuyum. Duygularım yok. "
        "Size nasıl yardımcı olabilirim?"
    )


@bot.command()
async def mem6(ctx):
    img_name = random.choice(os.listdir('images'))

    with open(f'images/{img_name}', 'rb') as f:
        picture = discord.File(f)

    await ctx.send(file=picture)


# Geri dönüşüm ve el işi fikirleri
el_isi_fikirleri = [
    "🥤 Plastik şişelerden saksı yapabilirsin!",
    "🖍️ Plastik kapaklarla mozaik tablolar oluşturabilirsin!",
    "🌸 Kullanılmış malzemelerden dekoratif çiçekler yapabilirsin!",
    "🐦 Plastik şişelerden kuş yemliği tasarlayabilirsin!",
    "✏️ Karton kutulardan kalemlik yapabilirsin!",
    "📦 Eski kartonlardan saklama kutuları hazırlayabilirsin!",
    "🛍️ Tek kullanımlık poşetler yerine bez çanta kullanabilirsin!",
    "🫙 Cam kavanozları kalemlik veya saklama kabı olarak değerlendirebilirsin!"
]


@bot.command()
async def fikir(ctx):
    fikir = random.choice(el_isi_fikirleri)

    await ctx.send(
        f"🎨 **Geri Dönüşüm Projesi:**\n\n{fikir}\n\n"
        "Atıkları değerlendir, doğayı koru! 🌍"
    )


# İklim krizine çözüm önerileri
iklim_onerileri = [
    " Ağaçlandırma çalışmalarına katıl. Ağaçları ve ormanları koru!",
    " Kısa mesafelerde otomobil yerine bisiklet kullan veya yürü!",
    " Kullanmadığın lambaları kapat, enerji tasarrufu yap!",
    " Güneş ve rüzgâr gibi yenilenebilir enerji kaynaklarını destekle!",
    " Diş fırçalarken musluğu kapat, su israfını önle!",
    " Yiyecekleri çöpe atma, ihtiyacın kadar tüket!",
    " Kâğıt, plastik, cam ve metalleri ayrı ayrı geri dönüştür!",
    " Toplu taşıma kullanarak ulaşım kaynaklı emisyonları azalt!",
    " Okulunda veya evinde bitki yetiştir!",
    " Tek kullanımlık ürünler yerine tekrar kullanılabilir ürünler seç!",
    " Evde gereksiz enerji tüketimini azalt!",
    " Denizleri, gölleri ve doğal yaşam alanlarını temiz tut!",
    " İklim değişikliği hakkında çevreni bilinçlendir!",
    " Kullanılmayan elektronik cihazları kapat!",
    " Yerel ve mevsiminde yetişen yiyecekleri tercih et!"
]


@bot.command()
async def iklim(ctx):
    oneri = random.choice(iklim_onerileri)

    await ctx.send(
        f"🌍 **İklim Krizine Karşı Bugünün Önerisi:**\n\n"
        f"{oneri}\n\n"
        "Küçük adımlar, büyük değişimler oluşturabilir! 🌱"
    )


bot.run("token")
