import random


def gerar_texto(produto):

    modelos = [

        f"""
🔥 OFERTA ENCONTRADA

{produto['nome']}

💰 Apenas R$ {produto['preco']}

🛒 {produto['link']}
""",

        f"""
🚨 PREÇO BAIXOU

{produto['nome']}

💵 R$ {produto['preco']}

👉 {produto['link']}
""",

        f"""
💥 ACHADINHO SHOPEE

{produto['nome']}

🔥 R$ {produto['preco']}

🛍️ {produto['link']}
""",

f"""
🔥 SUPER OFERTA

{produto['nome']}

💰 Apenas R$ {produto['preco']}

🛒 {produto['link']}
""",

f"""
⚡ PROMOÇÃO RELÂMPAGO

{produto['nome']}

💵 R$ {produto['preco']}

👉 {produto['link']}
""",

f"""
🚨 ACHADINHO DO MOMENTO

{produto['nome']}

🔥 R$ {produto['preco']}

🛍️ {produto['link']}
""",

f"""
💥 NÃO PERCA ESSA OPORTUNIDADE

{produto['nome']}

💰 R$ {produto['preco']}

🛒 {produto['link']}
""",

f"""
🔥 OFERTA EXCLUSIVA SHOPEE

{produto['nome']}

💵 Apenas R$ {produto['preco']}

👉 {produto['link']}
""",

f"""
🚀 DESCONTO ESPECIAL

{produto['nome']}

💰 R$ {produto['preco']}

🛒 {produto['link']}
""",

f"""
⚠️ ÚLTIMAS UNIDADES

{produto['nome']}

🔥 R$ {produto['preco']}

👉 {produto['link']}
""",

f"""
💎 ACHADINHO PERFEITO

{produto['nome']}

💰 Apenas R$ {produto['preco']}

🛍️ {produto['link']}
""",

f"""
🔥 VALE MUITO A PENA

{produto['nome']}

💵 R$ {produto['preco']}

👉 {produto['link']}
""",

f"""
🚨 PROMOÇÃO IMPERDÍVEL

{produto['nome']}

💰 R$ {produto['preco']}

🛒 {produto['link']}
""",

f"""
⚡ PREÇO BAIXÍSSIMO

{produto['nome']}

🔥 Apenas R$ {produto['preco']}

👉 {produto['link']}
""",

f"""
💥 TOP ACHADINHO SHOPEE

{produto['nome']}

💰 R$ {produto['preco']}

🛍️ {produto['link']}
""",

f"""
🔥 OPORTUNIDADE ÚNICA

{produto['nome']}

💵 R$ {produto['preco']}

👉 {produto['link']}
""",

f"""
🚨 CORRE QUE ACABA RÁPIDO

{produto['nome']}

💰 R$ {produto['preco']}

🛒 {produto['link']}
""",

f"""
💎 PRODUTO MAIS VENDIDO

{produto['nome']}

🔥 R$ {produto['preco']}

👉 {produto['link']}
""",

f"""
⚡ ACHADINHO BARATINHO

{produto['nome']}

💰 Apenas R$ {produto['preco']}

🛍️ {produto['link']}
""",

f"""
🔥 OFERTA DO DIA

{produto['nome']}

💵 R$ {produto['preco']}

👉 {produto['link']}
"""

    ]

    return random.choice(modelos)