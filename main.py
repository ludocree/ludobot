import os
import re

from telegram.ext import ApplicationBuilder, JobQueue, MessageHandler, filters
from apps.machine.machine import save, roll, leaderboard, start


job_queue = JobQueue()
app = ApplicationBuilder().token(os.getenv('LUDOBOT_TOKEN')).job_queue(job_queue).build()
app.job_queue.run_repeating(save, interval=60, first=0)
app.add_handler(MessageHandler(filters.Dice.SLOT_MACHINE, roll))
app.add_handler(
    MessageHandler(filters.TEXT & filters.Regex(re.compile(r'^leaderboard$', re.IGNORECASE)),leaderboard)
)
app.add_handler(
    MessageHandler(filters.TEXT & filters.Regex(re.compile(r'^ludobodobot start$', re.IGNORECASE)), start)
)
app.run_polling()
