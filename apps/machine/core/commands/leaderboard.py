from telegram import Update
from telegram.ext import ContextTypes

from apps.machine.core.commands.tools.message import get_leaderboard_message
from apps.machine.core.commands.tools.stats import stats


class Leaderboard:
    def __init__(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        self.update = update
        self.context = context
        self.message = self.update.message
        self.stats = stats[self.update.effective_chat.id][self.message.message_thread_id]

    async def get(self, size: int = 10):
        leaderboard = self.stats.items()
        leaderboard = sorted(leaderboard, key=lambda line: line[1]['balance'], reverse=True)[:size]
        lines = []
        for place, (user_id, user_storage) in enumerate(leaderboard):
            lines.append({
                'place': place+1,
                'name': (await self.context.bot.get_chat(user_id)).full_name,
                'balance': user_storage['balance']
            })
        return get_leaderboard_message(lines)
