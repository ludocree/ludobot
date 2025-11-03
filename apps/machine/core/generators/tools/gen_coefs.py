from collections import defaultdict
from random import SystemRandom

from apps.machine.core.commands.stats import Stats
from apps.machine.core.commands.tools.matrices import matrices


class Dice:
    def __init__(self):
        self.value = SystemRandom().randint(1, 64)

class Message:
    def __init__(self):
        self.dice = Dice()

class Chat:
    def __init__(self):
        self.id = ''

class User:
    def __init__(self):
        self.id = ''

class Update:
    def __init__(self):
        self.message = Message()
        self.effective_chat = Chat()
        self.effective_user = User()

def gen_coefs():
    user_matrices = defaultdict(int)
    for i in range(1, 3_000_001):
        stats = Stats(Update()).get_raw()
        if stats['matrix']:
            user_matrices[stats['matrix']['name']] += 1
    maxval = max(user_matrices.values())
    for matrix in matrices:
        if matrix['name'] == 'nothing':
            matrix['coef'] = 0
            continue
        if user_matrices.get(matrix['name']):
            matrix['coef'] = round(maxval / user_matrices.get(matrix['name']))
    new_matrices = str(matrices)
    new_matrices = 'matrices = ' + new_matrices
    new_matrices = new_matrices.replace('[{', '[\n    {')
    new_matrices = new_matrices.replace('}, ', '},\n    ')
    new_matrices = new_matrices.replace('}]', '},\n]\n')
    with open('./apps/machine/core/commands/tools/matrices.py', 'w', encoding='utf-8') as f:
        f.write(new_matrices)
