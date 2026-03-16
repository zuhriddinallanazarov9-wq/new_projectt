import telebot
import random
import sqlite3
import threading
import time
from telebot.types import InlineKeyboardMarkup, InlineKeyboardButton

TOKEN = "8403807766:AAFc_ZHhAE_q6AB-2VxetRLdS_iqDzcNZS4"
NIGHT_IMAGE = "https://i.imgur.com/6s9XQ9S.jpeg"
DAY_IMAGE = "https://i.imgur.com/VBqYB6B.jpeg"


bot = telebot.TeleBot(TOKEN)

conn = sqlite3.connect("mafia.db", check_same_thread=False)
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS users(
id INTEGER PRIMARY KEY,
wins INTEGER DEFAULT 0
)
""")

players = []
roles = {}
alive = []
votes = {}
night_actions = {}

game_started = False
phase = "day"

ADMIN_ID = 8333011154


def main_menu():
    kb = InlineKeyboardMarkup()
    kb.add(
        InlineKeyboardButton("🎮 Join", callback_data="join"),
        InlineKeyboardButton("👥 Players", callback_data="players")
    )
    kb.add(
        InlineKeyboardButton("🚀 Start Game", callback_data="start")
    )
    kb.add(
        InlineKeyboardButton("🏆 Leaderboard", callback_data="top")
    )
    return kb


@bot.message_handler(commands=['start'])
def start(msg):

    bot.send_message(
        msg.chat.id,
        "🎭 Mafia Game",
        reply_markup=main_menu()
    )


@bot.callback_query_handler(func=lambda call: True)
def callbacks(call):

    user = call.from_user.id

    if call.data == "join":

        if user not in players:
            players.append(user)

            cursor.execute(
                "INSERT OR IGNORE INTO users(id) VALUES(?)",
                (user,)
            )
            conn.commit()

            bot.answer_callback_query(call.id,"Joined game")

        else:
            bot.answer_callback_query(call.id,"Already joined")


    if call.data == "players":

        bot.send_message(
            call.message.chat.id,
            f"👥 Players: {len(players)}"
        )


    if call.data == "start":

        if user != ADMIN_ID:
            bot.answer_callback_query(call.id,"Admin only")
            return

        start_game(call.message.chat.id)


    if call.data == "top":

        data = cursor.execute(
            "SELECT id,wins FROM users ORDER BY wins DESC LIMIT 10"
        ).fetchall()

        text = "🏆 Leaderboard\n\n"

        for i,u in enumerate(data):
            text += f"{i+1}. {u[0]} - {u[1]} wins\n"

        bot.send_message(call.message.chat.id,text)

    if call.data == "night_info":
        bot.answer_callback_query(call.id)

        bot.send_message(
            call.message.chat.id,
            "🌙 Tun fazasi\n🔪 Mafia odam tanlaydi\n💉 Doktor davolaydi\n👮 Komissar tekshiradi"
        )




    if "kill_" in call.data:

        target = int(call.data.split("_")[1])
        night_actions["mafia"] = target
        bot.answer_callback_query(call.id,"Target selected")


    if "heal_" in call.data:

        target = int(call.data.split("_")[1])
        night_actions["doctor"] = target
        bot.answer_callback_query(call.id,"Saved")


    if "check_" in call.data:

        target = int(call.data.split("_")[1])
        role = roles.get(target,"Citizen")

        bot.send_message(
            call.from_user.id,
            f"🔍 Role: {role}"
        )


    if "vote_" in call.data:

        target = int(call.data.split("_")[1])

        if target not in votes:
            votes[target] = 0

        votes[target] += 1

        bot.answer_callback_query(call.id,"Vote counted")


def start_game(chat):

    global game_started
    global alive

    if len(players) < 4:
        bot.send_message(chat,"Need 4 players")
        return

    game_started = True

    role_list = ["Mafia","Doctor","Commissar"]

    while len(role_list) < len(players):
        role_list.append("Citizen")

    random.shuffle(role_list)

    for i,p in enumerate(players):

        roles[p] = role_list[i]
        alive.append(p)

        bot.send_message(
            p,
            f"🎭 Your role: {roles[p]}"
        )

    bot.send_photo(
        chat,
        DAY_IMAGE,
        caption="☀ Kun boshlandi\nKimni chiqaramiz?",
        reply_markup=player_keyboard("vote")
    )

    bot.send_photo(
        chat,
        NIGHT_IMAGE,
        caption="🌙 Tun boshlandi\nMafia odam tanlaydi",
        reply_markup=kb
    )

    threading.Thread(
        target=night_phase,
        args=(chat,)
    ).start()


def player_keyboard(prefix):

    kb = InlineKeyboardMarkup()

    for p in alive:

        kb.add(
            InlineKeyboardButton(
                str(p),
                callback_data=f"{prefix}_{p}"
            )
        )

    return kb


def night_phase(chat):

    global night_actions

    night_actions = {}

    for p in alive:

        role = roles[p]

        if role == "Mafia":

            bot.send_message(
                p,
                "Choose victim",
                reply_markup=player_keyboard("kill")
            )

        if role == "Doctor":

            bot.send_message(
                p,
                "Choose save",
                reply_markup=player_keyboard("heal")
            )

        if role == "Commissar":

            bot.send_message(
                p,
                "Choose check",
                reply_markup=player_keyboard("check")
            )

    time.sleep(30)

    resolve_night(chat)


def resolve_night(chat):

    victim = night_actions.get("mafia")
    saved = night_actions.get("doctor")

    if victim and victim != saved:

        alive.remove(victim)

        bot.send_message(
            chat,
            f"💀 Player {victim} died"
        )

    else:

        bot.send_message(
            chat,
            "No one died"
        )

    day_phase(chat)


def day_phase(chat):

    global votes

    votes = {}

    bot.send_message(
        chat,
        "☀ Day phase. Vote player",
        reply_markup=player_keyboard("vote")
    )

    time.sleep(30)

    if votes:

        kicked = max(votes,key=votes.get)

        if kicked in alive:
            alive.remove(kicked)

        bot.send_message(
            chat,
            f"🚫 Player {kicked} eliminated"
        )

    check_win(chat)


def check_win(chat):

    mafia = 0
    citizens = 0

    for p in alive:

        if roles[p] == "Mafia":
            mafia += 1
        else:
            citizens += 1

    if mafia == 0:

        bot.send_message(chat,"🏆 Citizens win")

        for p in alive:
            cursor.execute(
                "UPDATE users SET wins=wins+1 WHERE id=?",
                (p,)
            )

        conn.commit()

        reset_game()
        return

    if mafia >= citizens:

        bot.send_message(chat,"🔪 Mafia win")

        reset_game()
        return

    bot.send_message(chat,"🌙 Next night")

    night_phase(chat)


def reset_game():

    global players
    global roles
    global alive

    players = []
    roles = {}
    alive = []


bot.infinity_polling()