import asyncio
from aiogram import Bot, Dispatcher, F
from aiogram.types import Message, ReplyKeyboardMarkup, KeyboardButton, FSInputFile, InlineKeyboardButton, InlineKeyboardMarkup
from aiogram.filters import CommandStart


#callback.message	              Сообщение, под которым находятся кнопки
# callback.message.answer()	      Отправить НОВОЕ сообщение
# callback.message.edit_text()	  ИЗМЕНИТЬ текущее сообщение
# callback.answer()	              Убрать загрузку с кнопки


TOKEN = "8631838279:AAHpb8-w8k1_RL1xksjOrmrmjJKDGtWZ4Og"

bot = Bot(token = TOKEN)     # Ты “подключаешься” к Telegram.
dp = Dispatcher()            # Готовится система обработки сообщений

kback = InlineKeyboardMarkup(
    inline_keyboard=[
        [InlineKeyboardButton(text="Назад", callback_data="back_to_menu")] 
    ]   
)
kb = InlineKeyboardMarkup(                # создаёт клавиатуру где кнопки прикреплены к соо
    inline_keyboard=[                     # список кнопок
        [InlineKeyboardButton(text="Расписание сеансов", callback_data="schedule")], # одна кнопка в одной строке
        [InlineKeyboardButton(text="Голосование за фильм", callback_data="voting")],
        [InlineKeyboardButton(text="Бронь пуфиков", callback_data="booking")],
    ]   
    # resize_keyboard=True,
    # is_persistent=True
)


@dp.message(CommandStart())                # если пользователь написал /start — запусти функцию
async def start(message: Message):         # в функцию приходит сообщение от пользователя (async - именно телеграмм)
    
    photo = FSInputFile("open_window.png") # FSInputFile — открывает файл картинки с компьютера
    # 1. Отправляем фото БЕЗ кнопок
    await message.answer_photo(
        photo=photo,
        caption="🍿 КИНО В ГУУ\nПривет! Это Cinema Guu — твой студенческий кинотеатр.\n \n"
        "🎬 **Что я умею:**\n"
        "• Показывать расписание сеансов\n"
        "• Собирать голоса за фильмы\n"
        "• Бронировать пуфики для киновечеров\n\n"
        "Выбирай кнопки ниже и погнали смотреть кино! 🎓🍿",
        reply_markup=kb,
    )


@dp.callback_query(F.data == "back_to_menu")
async def back_to_menu(callback):
    photo = FSInputFile("open_window.png")

    await callback.message.answer_photo(
        photo=photo,
        caption="🍿 КИНО В ГУУ\nПривет! Это Cinema Guu — твой студенческий кинотеатр.\n \n"
        "🎬 **Что я умею:**\n"
        "• Показывать расписание сеансов\n"
        "• Собирать голоса за фильмы\n"
        "• Бронировать пуфики для киновечеров\n\n"
        "Выбирай кнопки ниже и погнали смотреть кино! 🎓🍿",
        reply_markup=kb,
    )
    await callback.answer()



# Обработчик для кнопки "Расписание сеансов"
# для Inline кнопок используем callback_query, а не message
@dp.callback_query(F.data == "schedule")
async def schedule(callback):
    await callback.message.answer(
        """🎬 CINEMA GUU | 16 июня – 15 июля

ПН 17:00 – Оппенгеймер (У-202)
СР 18:30 – Барби (Акт. зал)
ПТ 16:00 – Форсаж 10 (У-202)

ПН 18:00 – Человек-паук (У-202)
СР 17:30 – Студ. короткий метр (Акт. зал)
ПТ 19:00 – Голодные игры (У-202)

ПН 17:00 – Дюна 2 (Акт. зал)
СР 18:30 – Три богатыря (У-202)
ПТ 16:30 – Мальчик и птица (У-202)

ПН 18:00 – Онли-бот (Акт. зал)
СР 17:00 – Вонка (У-202)
ПТ 19:30 – Наполеон (У-202)

🎟 Бронь пуфиков через бота""",
        reply_markup=kback
    )
    await callback.answer()


async def main():
    await dp.start_polling(bot)

    # start_polling() — это бесконечный цикл (long polling), который:
    # Каждые несколько секунд спрашивает у серверов Telegram: «Есть ли новые сообщения?»
    # Если есть — передаёт их в твой Dispatcher (dp), который потом запускает нужные обработчики (@dp.message(...)).

if __name__ == "__main__":
    asyncio.run(main())
