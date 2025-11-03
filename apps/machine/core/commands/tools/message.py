import textwrap

from apps.machine.core.commands.tools.slots import slot_to_emoji


def get_stats_message(stats: dict[str,any]):
    message = ''
    if stats['matrix']:
        matrix = stats['matrix']['value']
        matrix = matrix.replace('0', '⬜')
        matrix = matrix.replace('1', slot_to_emoji[stats['slot']])
        matrix = textwrap.wrap(matrix, 3)
        matrix = '\n'.join(matrix)
        message = f'<b>{stats['balance']}</b>\n\n{stats['matrix']['name']}\n{matrix}'
    return message

def get_leaderboard_message(lines: list[dict[str,any]]):
    leaderboard_message = ''
    for line in lines:
        leaderboard_message += f"<b>{line['place']}</b>. {line['name']} {line['balance']}\n"
    return leaderboard_message
