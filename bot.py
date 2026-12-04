
import os
import logging
from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes

logging.basicConfig(level=logging.INFO)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "⚽ Bienvenue dans CORNERS MASTER AI !\n"
        "Tape /aide pour découvrir mes commandes."
    )

async def aide(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "📊 ANALYSE DES CORNERS\n\n"
        "Utilise cette commande :\n"
        "/analyse 6.8 5.9 4.2 5.1 7 8\n\n"
        "Ordre des chiffres :\n"
        "Moyenne domicile, moyenne extérieur,\n"
        "corners concédés domicile, corners concédés extérieur,\n"
        "réussites +6,5 domicile sur 10,\n"
        "réussites +6,5 extérieur sur 10."
    )

async def analyse(update: Update, context: ContextTypes.DEFAULT_TYPE):
    try:
        if len(context.args) != 6:
            raise ValueError()

        h, a, hc, ac, hr, ar = [
            float(x.replace(",", ".")) for x in context.args
        ]

        if min(h, a, hc, ac) < 0 or not (0 <= hr <= 10 and 0 <= ar <= 10):
            raise ValueError()

        domicile = (h + ac) / 2
        exterieur = (a + hc) / 2
        total = domicile + exterieur
        reussite = (hr + ar) / 2

        if total >= 10 and reussite >= 7.5:
            conseil = "+8,5 à examiner"
        elif total >= 9 and reussite >= 7:
            conseil = "+7,5 à examiner"
        elif total >= 8 and reussite >= 6.5:
            conseil = "+6,5 à examiner"
        else:
            conseil = "Pas de pari conseillé"

        await update.message.reply_text(
            "📈 CORNERS MASTER AI\n\n"
            f"Domicile : {domicile:.1f} corners\n"
            f"Extérieur : {exterieur:.1f} corners\n"
            f"Total estimé : {total:.1f} corners\n"
            f"Réussite moyenne : {reussite*10:.0f}/10\n\n"
            f"🎯 Conseil : {conseil}\n\n"
            "⚠️ Estimation statistique, sans garantie."
        )
    except ValueError:
        await update.message.reply_text(
            "Format incorrect. Exemple :\n"
            "/analyse 6.8 5.9 4.2 5.1 7 8"
        )

def main():
    token = os.getenv("BOT_TOKEN")
    if not token:
        raise RuntimeError("BOT_TOKEN manquant")

    app = Application.builder().token(token).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("aide", aide))
    app.add_handler(CommandHandler("analyse", analyse))
    app.run_polling()

if __name__ == "__main__":
    main()
