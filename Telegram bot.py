from aiogram import Bot, Dispatcher, types
from aiogram.types import Message
from aiogram.filters import Command
from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton
from aiogram import F
from aiogram.fsm.state import State, StatesGroup
from aiogram.fsm.context import FSMContext
import asyncio

API_TOKEN = "6408839063:AAGrmRcY5PbVFZcLfvYOXPeG01U4p_u6MKU"

bot = Bot(token=API_TOKEN)
ADMINS = [1780604863, 6668465923]
dp = Dispatcher()
class AddMovie(StatesGroup):
    id = State()
    file = State()
    title = State()
    year = State()
    genre = State()
    language = State()


CHANNELS = [
    "@zenitsu_so2"
]

async def check_subscriptions(user_id: int) -> bool:
    for channel in CHANNELS:
        try:
            member = await bot.get_chat_member(channel, user_id)
            if member.status not in ["member", "administrator", "creator"]:
                return False
        except:
            return False
    # Bu yerda foydalanuvchining obunalarini tekshirish logikasi bo'ladi
    # Hozircha har doim True qaytaramiz
    return True
# Kino bazasi: ID -> fayl nomi va ma'lumot
kino_bazasi = {
    "101": {
        "file": "BAACAgQAAxkBAAMIaVuLrMRGZofhsgiJ3mrLteJg7pYAAtgNAAItnbFT_f3GN_yXTl44BA",
        "title": "Uddalab bo'lmas topshiriq-6",
        "year": "2018",
        "genre": "Detektiv",
        "language": "Uzbek"
    },
    "102": {
        "file": "BAACAgEAAxkBAAMKaVuODb9RsXCFzXbklUPx3eR3CY8AAicEAAIqgjFFMy2b2EmKp7A4BA",
        "title": "Uddalab bo'lmas topshiriq-7",
        "year": "2023",
        "genre": "Detektiv",
        "language": "Uzbek"
    },
    "103": {
        "file": "BAACAgQAAxkBAAMYaVuWqxEJbg9RtpW_tM6SMdAcYzUAAtcNAAItnbFTHU3SdJNrg5A4BA",
        "title": "Uddalab bo'lmas topshiriq-5",
        "year": "2015",
        "genre": "Detektiv",
        "language": "Uzbek"
    },
    "104": {
        "file": "BAACAgQAAxkBAAMcaVuW5v9upIAx9Vwc11ZfdnTqhiAAAtYNAAItnbFTV8g6Mf3aPz44BA",
        "title": "Uddalab bo'lmas topshiriq-4",
        "year": "2011",
        "genre": "Detektiv",
        "language": "Uzbek"
    },
    "105": {
        "file": "BAACAgQAAxkBAAMeaVuW7MZuuRMAAYmSWKo5uR12cxcjAALTDQACLZ2xU1lPIodNU7dUOAQ",
        "title": "Uddalab bo'lmas topshiriq-3",
        "year": "2006",
        "genre": "Detektiv",
        "language": "Uzbek"
    },
    "106": {
        "file": "BAACAgQAAxkBAAMgaVuW8KdpFC6NCR_FVLWvd1QkSmUAAtANAAItnbFTf8bFGU2DNbE4BA",
        "title": "Uddalab bo'lmas topshiriq-2",
        "year": "2000",
        "genre": "Detektiv",
        "language": "Uzbek"
    },
    "107": {
        "file": "BAACAgQAAxkBAAMiaVuW9DtabRhPJKNMFQUCBRv6KFUAAs8NAAItnbFTh04OFdUcezM4BA",
        "title": "Uddalab bo'lmas topshiriq-1",
        "year": "1996",
        "genre": "Detektiv",
        "language": "Uzbek"
    },
    "108": {
        "file": " BAACAgEAAxkBAAMkaVuW-Qph_UACXXfHakVeh6kKl2MAArACAAJiqYFFZYNTI1_r3Ss4BA",
        "title": "Jek Richer",
        "year": "2012",
        "genre": "Jangari",
        "language": "Uzbek"
    },
    "109": {
        "file": "BAACAgQAAxkBAAMmaVuW_Ri_5WN9I0HrEy4Q5XMAAYTsAAKhCAACXvzJUIYTtO89XuPUOAQ",
        "title": "Killer",
        "year": "2018",
        "genre": "Jangari",
        "language": "Uzbek"
    },
    "110": {
        "file": "BAACAgQAAxkBAAMoaVuXAeKiQCjJCVhHMHOAcIpTxCYAAhsJAAJrQblT3lwuf6Dz7_k4BA",
        "title": "Ghajini",
        "year": "None",
        "genre": "Jangari",
        "language": "Uzbek"
    },
    "111": {
        "file": "BAACAgQAAxkBAAMqaVuXBgjinF-T-favaClVrafBahAAApomAALGz_hTjfSro9Lku3E4BA",
        "title": "Uni o'limdan qaytar",
        "year": "2025",
        "genre": "Jangari",
        "language": "Uzbek"
    },
    "112": {
        "file": "BAACAgQAAxkBAAMsaVuXCltfYAwXtUbUXASrRzpeGyYAAuMXAAJUUbBTBNUhSxzw7cY4BA",
        "title": " Yengilmas Gvardiya 2",
        "year": "2025",
        "genre": "Jangari",
        "language": "Uzbek"
    },
    "113": {
        "file": "BAACAgIAAxkBAAMuaVuXDg3CB3JBaQnsOclOJa2qHcsAAi9-AAJbc_FLY9MDrCm1uUM4BA",
        "title": " Daxshat Domida/ Qo'rquv To'ri",
        "year": "2023",
        "genre": "Daxshatlik",
        "language": "Uzbek"
    },
    "114": {
        "file": "BAACAgQAAxkBAAMwaVuXGcjnrenbflza63DbYI8Y9toAAgETAALIDklSVUEFZtc_OCQ4BA",
        "title": "O'lim Changalida",
        "year": "2020",
        "genre": "Jangari/Drama",
        "language": "Uzbek"
    },
    "115": {
        "file": "BAACAgQAAxkBAAMyaVuXOznn42C_aAdoviP6HJdnv-wAAhYJAAItndlTO5LZJkfg5_44BA",
        "title": "Akvamen",
        "year": "None",
        "genre": "Jangari/Fantastika",
        "language": "Uzbek"
    },
    "116": {
        "file": "BAACAgEAAxkBAAM0aVuXPtXpehflV-zahMzBra8hGycAAjQCAALWgahHvBhinzbxxTs4BA ",
        "title": "Yangi Mutantlar",
        "year": "2016",
        "genre": "Daxshatlik/Ujas",
        "language": "Uzbek"
    },
    "117": {
        "file": "BAACAgEAAxkBAAM2aVuXQTEWA4U_yxOboJzrhtMO1kEAAlwBAAIzNKhH7U1FW-KB_KY4BA",
        "title": "Logan",
        "year": "2021",
        "genre": "Sarguzasht",
        "language": "Uzbek"
    },
    "118": {
        "file": "BAACAgEAAxkBAAM4aVuXRbR5hiagUsI_t3cB-dPMqXEAAlgBAAIzNKhHMquwfP-nggo4BA",
        "title": "O'lmas",
        "year": "2016",
        "genre": "Fantastika/Jangari",
        "language": "Uzbek"
    },
    "119": {
        "file": "BAACAgEAAxkBAAM6aVuXSNioSyUv9k-Rwv3DPzrcTC8AAlsBAAIzNKhHSJQXqykhBoM4BA",
        "title": "G'aroyib odamlar:Qora feniks",
        "year": "2018",
        "genre": "Daxshatlik/Jangari",
        "language": "Uzbek"
    },
    "120": {
        "file": "BAACAgEAAxkBAAM8aVuXTM7QCAEgJb1QIzMuMlf-mwUAAloBAAIzNKhH5Vr4Vzad2cs4BA",
        "title": "G'aroyib Odamlar: Apokalipsis",
        "year": "2020",
        "genre": "Daxshatlik/Jangari",
        "language": "Uzbek"
    },
    "121": {
        "file": " BAACAgEAAxkBAAM-aVuXT-CKbYbWBh5FOvQq2IxybGIAAlkBAAIzNKhHvIZrZWGaYrs4BA",
        "title": "G'aroyib odamlar: O'tkan kelajak",
        "year": "None",
        "genre": "Jangari/Fantastik",
        "language": "Uzbek"
    },
    "122": {
        "file": "BAACAgIAAxkBAANAaVuYAxPA--t1HaDPlzrFrtr9ILYAAgFFAAKTa5lJWYpPtmZIqGk4BA",
        "title": "Jang Klubi (Fight Club)",
        "year": "1999",
        "genre": "Jangari/Drama",
        "language": "Uzbek"
    },
    "123": {
        "file": "BAACAgEAAxkBAANCaVuYJX1MJEj6-lOvH4L2utttWwADqAADJYHwR8OuNfyF92OyOAQ",
        "title": "Cho'qintirgan Ota 1-qism",
        "year": "2010",
        "genre": "Jangari",
        "language": "Uzbek"
    },
    "124": {
        "file": "BAACAgEAAxkBAANEaVuYKV4--FuNoNYfOJPbXkkAAfW3AAJoAgACPdzpRZslsPDaWNhkOAQ",
        "title": "Cho'qintirgan Ota 2-qism",
        "year": "2012",
        "genre": "Jangari",
        "language": "Uzbek"
    },
    "125": {
        "file": "BAACAgEAAxkBAANGaVuYLYMr2IgXFfGjBO2sMS3w_nsAAk4DAAIcBRlGOXMDCmqB7304BA",
        "title": "Cho'qintirgan Ota 3-qism",
        "year": "2014",
        "genre": "Jangari",
        "language": "Uzbek"
    },
    "126": {
        "file": "BAACAgQAAxkBAANIaVuYOvDG4hozhoBKQICCmUGELQUAAnIUAAIG9ThSxSR2f-1rlbs4BA",
        "title": "Yetti",
        "year": "1995",
        "genre": "Jinoyatchilik",
        "language": "Uzbek"
    },
    "127": {
        "file": "BAACAgQAAxkBAANKaVuYl2Pf28ok08EVGuAMUd2SKrMAAvMRAAJKOOBRsgoWwahA3hA4BA",
        "title": "Uolt strit bo'risi",
        "year": "2014",
        "genre": "Drama/Komediya",
        "language": "Uzbek"
    },
    "128": {
        "file": "BAACAgQAAxkBAANMaVvarHLLlalS5hb1_TZKODJn4ZQAAhUJAAJeJbhQJYURZdlwVpM4BA",
        "title": "Muzeydagi tun-3",
        "year": "2014",
        "genre": "Komediya/Fantastik",
        "language": "Uzbek"
    },
    "129": {
        "file": "BAACAgQAAxkBAANSaVvbngWrJRCPUz5KJ2KpAlsO0LQAAhgJAAJeJbhQdmFr5YDXgLI4BA",
        "title": "Muzeydagi tun-2",
        "year": "2009",
        "genre": "Komediya/Fantastik",
        "language": "Uzbek"
    },
    "130": {
        "file": "BAACAgQAAxkBAANUaVvbpHdMhV-vSz30V6_wW2oLF6UAAjEJAAL767lQvHDhYbQNGVQ4BA",
        "title": "Muzeydagi tun-1",
        "year": "2006",
        "genre": "Komediya/Fantastik",
        "language": "Uzbek"
    },
    "131": {
        "file": "BAACAgEAAxkBAANWaVvejAcPVwhBVxxUJKdn5Z9Dcc0AAsQDAAL-h9lGL7SJa2o8Sik4BA",
        "title": "Dedpul 1",
        "year": "2005",
        "genre": "Jangari/Fantastik",
        "language": "Uzbek"
    },
    "132": {
        "file": "BAACAgEAAxkBAANYaVvekVnfQ-uP-qX68ZZpxUK2C5cAAsYDAAL-h9lG7F96xJPgTr44BA",
        "title": "Dedpul 2",
        "year": "2018",
        "genre": "Jangari/Fantastik",
        "language": "Uzbek"
    },
    "133": {
        "file": "BAACAgIAAxkBAANaaVvemUXvUZsgGURQ0fM5BAgl0MQAAjcSAAJDUEBK154M4gfwYWY4BA",
        "title": "Mortal Kombat",
        "year": "2024",
        "genre": "Jangari/Fantastik",
        "language": "Uzbek"
    },
    "134": {
        "file": "BAACAgEAAxkBAANcaVven6svRO6c-d5rCPAg0t_iBk4AAnUBAALK9aBHVMM3YSlFpLg4BA",
        "title": "Qasoskorlar: Final",
        "year": "None",
        "genre": "Fantastik",
        "language": "Uzbek"
    },
    "135": {
        "file": "BAACAgEAAxkBAANeaVveo64NxqBBm8D-lGdBUASOGD8AAl8BAAJfKaFHWs1fsBamBO04BA",
        "title": "Qasoskorlar:Cheksizlik jangi",
        "year": "2018",
        "genre": "Fantastik",
        "language": "Uzbek"
    }
}
def subscription_keyboard():
    keyboard= InlineKeyboardMarkup(inline_keyboard=[])

    for ch in CHANNELS:
        keyboard.inline_keyboard.append([
            InlineKeyboardButton(
                text=f"+ Obuna bo'ling: {ch}",
                url=f"https://t.me/{ch.replace('@', '')}"
            )
        ])
    keyboard.inline_keyboard.append([
        InlineKeyboardButton(
            text="✅ Tekshirish",
            callback_data="check_sub"
        )    ])
    return keyboard
@dp.message(Command("admin"))
async def admin_panel(message: Message):
    if message.from_user.id in ADMINS:
        await message.answer(
            "Admin panel:\n"
            "/addmovie - Yangi kino qo'shish\n"
            "/broadcast - Xabar yuborish\n"
            "/list - Kinolar ro'yxati"
        )
@dp.message(Command("addmovie"))
async def add_movie_start(message: Message, state: FSMContext):
    if message.from_user.id not in ADMINS:
        await message.amswer("Siz admin emassiz!")
        return
    await message.answer("Kino ID ni yuboring (masalan: 200)")
    await state.set_state(AddMovie.id)

@dp.message(AddMovie.id)
async def add_movie_id(message: Message, state: FSMContext):
    await state.update_data(id=message.text.strip())
    await message.answer("Endi videoni yubor")
    await state.set_state(AddMovie.file)

@dp.message(AddMovie.file)
async def add_mmovie_file(message: Message, state: FSMContext):
    if not message.video:
        await message.answer("Iltimos, video fayl yuboring")
        return
    await state.update_data(file=message.video.file_id)
    await message.answer("Kino nomini kirgaz")
    await state.set_state(AddMovie.title)

@dp.message(AddMovie.title)
async def add_movie_title(message: Message, state: FSMContext):
    await state.update_data(title=message.text)
    await message.answer("Kino yilini kirgaz")
    await state.set_state(AddMovie.year)
@dp.message(AddMovie.year)
async def add_movie_year(message: Message, state: FSMContext):
    await state.update_data(year=message.text)
    await message.answer("Kino janrini kirgaz")
    await state.set_state(AddMovie.genre)
@dp.message(AddMovie.genre)
async def add_movie_genre(message: Message, state: FSMContext):
    await state.update_data(genre=message.text)
    await message.answer("Kino tilini kirgaz")
    await state.set_state(AddMovie.language)
@dp.message(AddMovie.language)
async def add_movie_finish(message: Message, state: FSMContext):
    data = await state.get_data()

    kino_bazasi[data["id"]] = {
        "file": data["file"],
        "title": data["title"],
        "year": data["year"],
        "genre": data["genre"],
        "language": message.text
    }
    await message.answer("Kino qo'shildi malades!")
    await state.clear()
@dp.message(Command("list"))
async def list_movies(message: Message):
    if message.from_user.id not in ADMINS:
        return
    await message.answer(f"Kino ro'yxati: {len(kino_bazasi)}")

@dp.message(Command("start"))
async def start(message: Message):
    is_subscribed = await check_subscriptions(message.from_user.id)
    if not is_subscribed:
        await message.answer(
            "📢 Kino botdan foydalanish uchun quyidagi kanallarga a’zo bo‘ling"
            " va tekshirish tugmasini bosing.",
            reply_markup=subscription_keyboard()

        )
        return
    await message.answer(" Qoyil! Endi kino ID sini yuboring 😊" )

@dp.callback_query(F.data == "check_sub")
async def check_sub_callback(callback: types.CallbackQuery):
    is_subscribed = await check_subscriptions(callback.from_user.id)

    if is_subscribed:
        await callback.message.answer("✅ Siz barcha kanallarga obuna bo'lgansiz!")
    else:
        await callback.message.answer("❌ Siz hali barcha kanallarga obuna bo'lmagansiz, iltimos obuna bo'ling va qayta tekshiring.",
        show_alert=True )

@dp.message()
async def send_kino(message: Message):
    is_subscribed = await check_subscriptions(message.from_user.id)
    if not is_subscribed:
        await message.reply("Iltimos, kino botdan foydalanish uchun yuqoridagi kanallarga obuna bo'ling.")
        return
    kino_id = message.text.strip()
    kino = kino_bazasi.get(kino_id)

    if kino:
        info = (
            f"{kino['title']}\n"
            f"Yil: {kino['year']}\n"
            f"Janr: {kino['genre']}\n"
            f"Tili: {kino['language']}"
        )
        await message.reply_video(
            video=kino["file"],
            caption=info
        )
    else:
        await message.reply("kechirasiz, bu ID ga mos kino topilmadi. Iltimos, boshqa ID ni yuboring.")



async def main():
    print("🤖 Kino bot ishga tushdi...")
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())