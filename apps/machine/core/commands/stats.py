from telegram import Update

from apps.machine.core.commands.tools.dice import dice_to_line
from apps.machine.core.commands.tools.message import get_stats_message
from apps.machine.core.commands.tools.stats import stats
from apps.machine.core.commands.tools.matrices import matrices
from apps.machine.core.commands.tools.slots import slot_coefs


class Stats:
    def __init__(self, update: Update):
        self.update = update
        self.message = self.update.message
        self.stats = stats[self.update.effective_chat.id][self.message.message_thread_id][self.update.effective_user.id]

    def get(self):
        return get_stats_message(self.get_raw())

    def get_raw(self):
        if self.message.forward_origin:
            return self.stats
        self.stats['matrix'] = None
        self.stats['message_matrix'] += dice_to_line(self.message.dice.value)
        if len(self.stats['message_matrix']) < 9:
            return self.stats
        for matrix in matrices:
            slot = ''
            for i, v in enumerate(self.stats['message_matrix']):
                if matrix['value'][i] == '1':
                    if not slot:
                        slot = v
                    if v != slot:
                        break
            else:
                self.stats['balance'] += matrix['coef'] * slot_coefs[slot]
                self.stats['matrix'] = matrix
                self.stats['slot'] = slot
                break
        self.stats['message_matrix'] = ''
        self.stats['rolls'] += 1
        return self.stats
