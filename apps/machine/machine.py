from telegram import Update
from telegram.ext import ContextTypes

from apps.machine.core.commands.stats import Stats
from apps.machine.core.commands.leaderboard import Leaderboard
from apps.machine.core.commands.tools.stats import save_chats, chat_started


# noinspection PyUnusedLocal
async def save(context: ContextTypes.DEFAULT_TYPE):
    save_chats()

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    Stats(update)
    await context.bot.send_message(
        chat_id=update.effective_chat.id,
        text='Эта игра алегория на саму жизнь',
        parse_mode='HTML',
        message_thread_id=update.message.message_thread_id,
    )

async def roll(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not chat_started(update):
        return
    stats_message = Stats(update).get()
    if stats_message:
        await context.bot.send_message(
            chat_id=update.effective_chat.id,
            text=stats_message,
            parse_mode='HTML',
            message_thread_id = update.message.message_thread_id,
        )

async def leaderboard(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not chat_started(update):
        return
    leaderboard_message = await Leaderboard(update, context).get()
    if leaderboard_message:
        await context.bot.send_message(
            chat_id=update.effective_chat.id,
            text=leaderboard_message,
            parse_mode='HTML',
            message_thread_id=update.message.message_thread_id,
        )
