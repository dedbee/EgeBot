import telebot
from telebot import types


TOKEN = '8204844500:AAG1mePjRocfzh-VwKCrp9asArkA6keYaz4'

bot = telebot.TeleBot(TOKEN)

materials = {
    "1": {
        "theory": "Легкая планиметрия",
        "links": [
            " 1) https://math-ege.sdamgia.ru/problem?id=1  — Сайт «Решу ЕГЭ» (задание 1)",
        ],
        "videos": [
            " 1) https://www.youtube.com/watch?v=V-k-iEQwUMk&list=PL95G7JZ3sUCiBNgx0946Gx8dag0qrsZoj&index=2 - разбор всех 1 задач из ФИПИ",
            " 2) https://www.youtube.com/watch?v=W4McXvQi5OY&list=PL95G7JZ3sUCh10Lm10LSbJIH6FbdOccdq&index=61 - разбор всех типов задач на углы",
            " 3) https://www.youtube.com/watch?v=rVPeH92BtPM&list=PL95G7JZ3sUCh10Lm10LSbJIH6FbdOccdq&index=62 - разбор задач на синус и косинус в треугольниках"
        ],
        "pdf": [
            "пока в процессе добавления"
        ]
    },
    "2": {
        "theory": "Векторы",
        "links": [
            " 1) https://math-ege.sdamgia.ru/problem?id=2 — Задание 2 на Решу ЕГЭ"
        ],
        "videos": [
            " 1) https://www.youtube.com/watch?v=UTxfi6mZWF4&list=PL95G7JZ3sUCiBNgx0946Gx8dag0qrsZoj&index=8 - задачи на векторы из сборника Ященко 2024г.",
            " 2) https://www.youtube.com/watch?v=hVvaELNsLuk&list=PL95G7JZ3sUCh10Lm10LSbJIH6FbdOccdq&index=108&t=1s - интенсив по 1 и 2 заданию."
        ],
        "pdf": "пока в процессе добавления"
    },
    # заполнить дальше
}


@bot.message_handler(commands=['start'])
def start(message):
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    markup.add(types.KeyboardButton("📚 Выбрать номер задания"))
    bot.send_message(message.chat.id,
                     "Привет! Я помогу тебе найти полезные ресурсы для подготовки к ЕГЭ по профильной математике.\n"
                     "Нажми кнопку ниже, чтобы выбрать номер задания 👇",
                     reply_markup=markup)


@bot.message_handler(func=lambda message: message.text == "📚 Выбрать номер задания")
def choose_task(message):
    markup = types.InlineKeyboardMarkup()
    for i in range(1, 20):
        markup.add(types.InlineKeyboardButton(text=f"Задание {i}", callback_data=str(i)))
    bot.send_message(message.chat.id, "Выбери номер задания:", reply_markup=markup)


@bot.callback_query_handler(func=lambda call: True)
def callback_query(call):
    task = call.data
    if task in materials:
        m = materials[task]
        text = f"📌 *Материалы для задания {task}:*\n\n"
        text += f"📖 Теория: {m['theory']}\n\n"

        text += "🌐 Полезные сайты:\n"
        for link in m['links']:
            text += f"- {link}\n"

        text += "\n🎥 Видео:\n"
        for vid in m['videos']:
            text += f"- {vid}\n"

        text += f"\n📂 PDF / Конспект:\n- {m['pdf']}\n"

        bot.send_message(call.message.chat.id, text, parse_mode="Markdown")
    else:
        bot.send_message(call.message.chat.id, "Материалы для этого задания ещё не добавлены(.")


bot.polling(none_stop=True)
