import asyncio
import logging
from aiogram import Bot, Dispatcher, F
from aiogram.filters import CommandStart
from aiogram.types import Message, InlineKeyboardMarkup, InlineKeyboardButton, CallbackQuery

# Bot tokeningizni shu yerga yozing
BOT_TOKEN = "8654884115:AAEA2aSHaQ2K_FW3gPsTEyCAKZh5agrMz7k"

# Loglarni sozlash
logging.basicConfig(level=logging.INFO)

bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()

# Manga ma'lumotlari bazasi (Oddiy namunaviy lug'at)
MANGA_DATA = {
    "naruto": {
        "title": "Naruto 🥷",
        "desc": "Eshonxo'jayev Naruto ismli yosh ninjaning qishloq rahbari (Xokage) bo'lish yo'lidagi sarguzashtlari.",
        "image": "https://images.justwatch.com/poster/8596232/s332/naruto.webp"
    },
    "one_piece": {
        "title": "One Piece 🏴‍☠️",
        "desc": "Monki D. Luffi va uning jamoasining dengiz qaroqchilari qiroli bo'lish va dunyodagi eng katta xazinani topish yo'lidagi sayohati.",
        "image": "https://m.media-amazon.com/images/M/MVmYTlhNzY5MTQtYjg2Mi00OTA4LWE0YmUtYTg4NjY1Yjg0N2JiXkEyXkFqcGc@._V1_.jpg"
    },
    "attack_on_titan": {
        "title": "Attack on Titan 🧱",
        "desc": "Insoniyatni devorlar ortida yashashga majbur qilgan ulkan titanlar va ularga qarshi kurashayotgan Eren Yegerning hikoyasi.",
        "image": "https://m.media-amazon.com/images/M/MVkYzA2MDYyYWEtNTVhYS00ZTBjLTk3MDYtYWFlYTg0M2I0M2FlXkEyXkFqcGc@._V1_.jpg"
    }
}


# Asosiy menyu tugmalari
def get_manga_keyboard():
    buttons = [
        [InlineKeyboardButton(text="Naruto 🥷", callback_data="manga_naruto")],
        [InlineKeyboardButton(text="One Piece 🏴‍☠️", callback_data="manga_one_piece")],
        [InlineKeyboardButton(text="Attack on Titan 🧱", callback_data="manga_attack_on_titan")]
    ]
    return InlineKeyboardMarkup(inline_keyboard=buttons)


# /start buyrug'i uchun handler
@dp.message(CommandStart())
async def start_cmd(message: Message):
    await message.answer(
        f"Salom, {message.from_user.full_name}! 👋\n"
        f"Manga botga xush kelibsiz. Quyidagi mangalardan birini tanlang va ma'lumot oling:",
        reply_markup=get_manga_keyboard()
    )


# Manga tanlangandagi callback handler
@dp.callback_query(F.data.startswith("manga_"))
async def show_manga_info(callback: CallbackQuery):
    manga_key = callback.data.split("_", 1)[1]  # 'naruto', 'one_piece' va hk.

    if manga_key in MANGA_DATA:
        manga = MANGA_DATA[manga_key]

        caption_text = f"📚 **{manga['title']}**\n\n{manga['desc']}"

        # Orqaga qaytish tugmasi
        back_keyboard = InlineKeyboardMarkup(inline_keyboard=[
            [InlineKeyboardButton(text="⬅️ Orqaga", callback_data="back_to_menu")]
        ])

        # Avvalgi xabarni o'chirib, yangi rasm va ma'lumot yuboramiz
        await callback.message.delete()
        await callback.message.answer_photo(
            photo=manga['image'],
            caption=caption_text,
            parse_mode="Markdown",
            reply_markup=back_keyboard
        )
    await callback.answer()


# Orqaga qaytish tugmasi handler
@dp.callback_query(F.data == "back_to_menu")
async def back_to_menu(callback: CallbackQuery):
    await callback.message.delete()
    await callback.message.answer(
        "Quyidagi mangalardan birini tanlang:",
        reply_markup=get_manga_keyboard()
    )
    await callback.answer()


# Botni ishga tushirish
async def main():
    print("Bot ishga tushdi...")
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())