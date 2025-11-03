import os
import pickle
from collections import defaultdict

from telegram import Update


def load_chats():
    if os.path.exists("service/storage/chats.pkl"):
        with open("service/storage/chats.pkl", "rb") as f:
            return pickle.load(f)
    return None

def save_chats():
    os.makedirs('service/storage/', exist_ok=True)
    with open("service/storage/chats.pkl", "wb") as f:
        pickle.dump(stats, f)

def make_user():
    return {
        'rolls': 0,
        'balance': 0,
        'matrix': None,
        'message_matrix': '',
        'slot': '',
    }

def make_users():
    return defaultdict(make_user)

def make_threads():
    return defaultdict(make_users)

def make_chats():
    return defaultdict(make_threads)

stats = load_chats() or make_chats()

def chat_started(update: Update):
    chat_id = update.effective_chat.id
    thread_id = update.message.message_thread_id
    return chat_id in stats and thread_id in stats[chat_id]
