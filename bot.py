```python
import telebot
import random

# Замени ТВОЙ_ТОКЕН на ключ, который дал BotFather (кавычки остапь!)
TOKEN = '8949788346:AAGCnIntIElA8cnDp_RI0bFUxAHv1tqmJbI'

bot = telebot.TeleBot(TOKEN)

# Список анекдотов/шуток
JOKES = [
    "— Семён, ты кем работаешь?\n— Я помогаю людям с психологическими проблемами.\n— О, ты психолог?\n— Нет, я продаю алкоголь.",
    "Учительница: 'Дети, кто считает себя глупым, встаньте'.\nВовочка встает.\n— Вовочка, ты что, считаешь себя глупым?\n— Нет, но как-то неловко, что вы одна стоите...",
    "Программист перед сном ставит на тумбочку два стакана: один с водой — если захочет пить, второй пустой — если не захочет.",
    "Мой план на день: 1. Попить кофе. 2. Пожаловаться на усталость. 3. Лечь спать."
]

# Список предсказаний (Шар судьбы)
ANSWERS = [
    "100% да!", "Даже не сомневайся", "Скорее всего да",
    "Спроси позже, я сплю", "Шансы 50 на 50",
    "Даже не думай!", "Звёзды говорят — нет", "Лучше не надо"
]

@bot.message_handler(commands=['start'])
def start_message(message):
    text = (
        f"Привет, {message.from_user.first_name}! 🤖\n\n"
        "Я твой развлекательный бот. Вот что я умею:\n"
        "🎲 /dice — Бросить кость (1-6)\n"
        "😂 /joke — Смешная шутка\n"
        "🔮 /ask <вопрос> — Шар предсказаний (напиши вопрос после команды)\n"
        "🪙 /coin — Монетка (Орёл или Решка)\n"
        "🥊 /duel — Вызвать на дуэль"
    )
    bot.reply_to(message, text)

@bot.message_handler(commands=['dice'])
def send_dice(message):
    bot.send_dice(message.chat.id, emoji="🎲")

@bot.message_handler(commands=['joke'])
def send_joke(message):
    bot.reply_to(message, random.choice(JOKES))

@bot.message_handler(commands=['coin'])
def send_coin(message):
    res = random.choice(["🪙 Выпал ОРЁЛ!", "🪙 Выпала РЕШКА!"])
    bot.reply_to(message, res)

@bot.message_handler(commands=['ask'])
def ask_oracle(message):
    # Проверяем, написал ли пользователь вопрос
    if len(message.text.split()) > 1:
        bot.reply_to(message, f"🔮 Отвечаю: {random.choice(ANSWERS)}")
    else:
        bot.reply_to(message, "Задай вопрос после команды! Например: `/ask Я сегодня выиграю?`", parse_mode="Markdown")

@bot.message_handler(commands=['duel'])
def duel(message):
    my_score = random.randint(1, 100)
    bot_score = random
  .randint(1, 100)
    
    if my_score > bot_score:
        res = f"⚔️ Твоя сила: {my_score} | Сила бота: {bot_score}\n🎉 Ты ПОБЕДИЛ!"
    elif my_score < bot_score:
        res = f"⚔️ Твоя сила: {my_score} | Сила бота: {bot_score}\n💀 Бот победил тебя..."
    else:
        res = f"⚔️ У обоих сила: {my_score}\n🤝 Ничья!"
        
    bot.reply_to(message, res)

# Запуск бота
print("Бот запущен!")
bot.polling(none_stop=True)
```
