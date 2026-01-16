from telebot import types

from db import insert_rating, get_average_rating  # Import functions from db.py

# Initialize bot and dispatcher
bot_token = "7814060635:AAF6_xs6_jaeRYe-meoXK9Hx0LizcmMIa9M"  # Replace with your actual token
bot = Bot(token=bot_token)
dp = Dispatcher()

doctor_names = [
    "Лікар УЗД 1", "Лікар УЗД 2", "Педіатр 1", "Педіатр 2",
    "Отоларинголог 1", "Отоларинголог 2", "Кардіолог 1", "Кардіолог 2",
    "Гастроентеролог 1", "Гастроентеролог 2", "Дерматолог 1", "Дерматолог 2",
    "Невролог 1", "Невролог 2", "Травматолог 1", "Травматолог 2",
    "Ендокринолог 1", "Ендокринолог 2", "Хірург 1", "Хірург 2"
]

# Start command handler
async def send_welcome(message: types.Message):
    buttons = [
        [InlineKeyboardButton(text="УЗД діагностика", callback_data="УЗД діагностика")],
        [InlineKeyboardButton(text="Педіатр", callback_data="Педіатр")],
        [InlineKeyboardButton(text="Отоларинголог", callback_data="Отоларинголог")],
        [InlineKeyboardButton(text="Кардіолог", callback_data="Кардіолог")],
        [InlineKeyboardButton(text="Гастроентеролог", callback_data="Гастроентеролог")],
        [InlineKeyboardButton(text="Дерматолог", callback_data="Дерматолог")],
        [InlineKeyboardButton(text="Невролог", callback_data="Невролог")],
        [InlineKeyboardButton(text="Травматолог", callback_data="Травматолог")],
        [InlineKeyboardButton(text="Ендокринолог", callback_data="Ендокринолог")],
        [InlineKeyboardButton(text="Хірург", callback_data="Хірург")]
    ]
    keyboard = InlineKeyboardMarkup(inline_keyboard=buttons)
    await message.answer(
        "Привіт! Вітаємо в офіційному Telegram-боті Луцької міської клінічної лікарні. Якого спеціаліста потрібна допомога?",
        reply_markup=keyboard
    )

# Function to display doctor information menu
async def show_doctor_menu(call, doctor_name):
    doctor_buttons = [
        [InlineKeyboardButton(text="1. Номер телефону", callback_data="номер телефону")],
        [InlineKeyboardButton(text="2. Розклад", callback_data="розклад")],
        [InlineKeyboardButton(text="3. Місцезнаходження", callback_data="місцезнаходження")],
        [InlineKeyboardButton(text="4. Подивитися рейтинг", callback_data="подивитися рейтинг")],
        [InlineKeyboardButton(text="5. Поставити оцінку", callback_data="поставити оцінку")],
        [InlineKeyboardButton(text="Відмінити", callback_data="відмінити")]
    ]
    doctor_menu = InlineKeyboardMarkup(inline_keyboard=doctor_buttons)
    await call.message.edit_text(f"Ви обрали {doctor_name}. Ось його інформація:", reply_markup=doctor_menu)

# Callback query handler
async def handle_callback_query(call: types.CallbackQuery):
    if call.data == "УЗД діагностика":
        uzd_buttons = [
            [InlineKeyboardButton(text="Лікар УЗД 1", callback_data="Лікар УЗД 1")],
            [InlineKeyboardButton(text="Лікар УЗД 2", callback_data="Лікар УЗД 2")]
        ]
        uzd_keyboard = InlineKeyboardMarkup(inline_keyboard=uzd_buttons)
        await call.message.edit_text("Оберіть лікаря з розділу УЗД діагностика:", reply_markup=uzd_keyboard)

    elif call.data == "Лікар УЗД 1" or call.data == "Лікар УЗД 2":
        await show_doctor_menu(call, doctor_name=call.data)

    elif call.data == "номер телефону":
        doctor_name = call.message.text.split()[2]
        if doctor_name == "Лікар УЗД 1":
            await call.message.answer("📞 Лікар УЗД 1: +380 (68) 230 60 88")
        elif doctor_name == "Лікар УЗД 2":
            await call.message.answer("📞 Лікар УЗД 2: +380 (99) 123 45 67")

    elif call.data == "розклад":
        doctor_name = call.message.text.split()[2]
        if doctor_name == "Лікар УЗД 1":
            await call.message.answer("🕒 Лікар УЗД 1: Пн-Нд: 09:00 - 17:00")
        elif doctor_name == "Лікар УЗД 2":
            await call.message.answer("🕒 Лікар УЗД 2: Пн-Пт: 10:00 - 18:00")

    elif call.data == "місцезнаходження":
        doctor_name = call.message.text.split()[2]
        if doctor_name == "Лікар УЗД 1":
            latitude, longitude = 50.76254512007152, 25.37599349481318
            await call.message.answer_location(latitude=latitude, longitude=longitude)
            await call.message.answer("📍 Лікар УЗД 1: м. Луцьк, пр. Відродження, 13")
        elif doctor_name == "Лікар УЗД 2":
            latitude, longitude = 50.749543, 25.320555
            await call.message.answer_location(latitude=latitude, longitude=longitude)
            await call.message.answer("📍 Лікар УЗД 2: м. Луцьк, вул. Лесі Українки, 25")

    elif call.data == "подивитися рейтинг":
        doctor_name = call.message.text.split()[2]
        avg_rating = get_average_rating(doctor_name)
        if avg_rating is not None:
            await call.message.answer(f"⭐️ Рейтинг {doctor_name}: {avg_rating:.1f}")
        else:
            await call.message.answer(f"⭐️ Середній рейтинг {doctor_name}: Немає даних")

    elif call.data == "поставити оцінку":
        rating_buttons = [
            [KeyboardButton(text="1.⭐️"), KeyboardButton(text="2.⭐️⭐️"),
             KeyboardButton(text="3.⭐️⭐️⭐️"), KeyboardButton(text="4.⭐️⭐️⭐️⭐️"),
             KeyboardButton(text="5.⭐️⭐️⭐️⭐️⭐️")]
        ]
        rating_keyboard = ReplyKeyboardMarkup(keyboard=rating_buttons, resize_keyboard=True)
        await call.message.answer("Дякуємо! Оберіть вашу оцінку:", reply_markup=rating_keyboard)

# Function to handle ratings
async def handle_rating(message: types.Message):
    try:
        rating = int(message.text[0])
        if message.reply_to_message and message.reply_to_message.text:
            doctor_name = "Лікар УЗД 1" if "Лікар УЗД 1" in message.reply_to_message.text else "Лікар УЗД 2"
            if 1 <= rating <= 5:
                insert_rating(doctor_name, rating)  # Save rating
                await message.answer(f"Дякуємо! Ви оцінили {doctor_name} на {rating}⭐️")
            else:
                await message.answer("Оцінка повинна бути від 1 до 5.")
    except ValueError:
        await message.answer("Будь ласка, введіть дійсну оцінку від 1 до 5.")

# Register handlers
dp.message.register(send_welcome, Command(commands=["start"]))
dp.callback_query.register(handle_callback_query)
dp.message.register(handle_rating)

# Run bot
if __name__ == "__main__":
    asyncio.run(dp.start_polling(bot))
