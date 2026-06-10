import random

TEMPLATES = [
"""🔥 OFERTA IMPERDÍVEL

{nome}

💰 Só {preco}

🛒 {link}

⏰ Aproveita antes que acabe!
""",

"""💥 ACHADINHO DO DIA

✨ {nome}

💖 Produto muito procurado!

💰 {preco}

🛒 {link}
""",

"""🚨 VOCÊ PRECISA VER ISSO

🔥 {nome}

💰 {preco}

🛒 {link}

⚡ Promoção por tempo limitado!
"""
]


def gerar_texto(produto):
    template = random.choice(TEMPLATES)

    return template.format(
        nome=produto["nome"],
        preco=produto["preco"],
        link=produto["link"]
    )