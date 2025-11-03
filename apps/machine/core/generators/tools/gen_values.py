import re


def gen_values():
    with open('_file/matrices.txt', encoding='utf-8') as f:
        lines = f.read().split('\n')
        lines = lines[lines.index('Description of combinations:') + 1:]
        matrices = ''
        matrices += 'matrices = [\n'
        ln = 0
        while ln < len(lines):
            line = lines[ln]
            if re.match(r'[⬜⬛\s]', line):
                name = lines[ln - 1]
                matrix = [lines[ln + i] for i in range(3)]
                matrix = [i.split() for i in matrix]
                matrix = [''.join(i) for i in zip(*matrix)]
                matrix = [i.replace('⬜', '1') for i in matrix]
                matrix = [i.replace('⬛', '0') for i in matrix]
                for i in matrix:
                    matrices += f"    {{'name': '{name}', 'value': '{i}', 'coef': 1}},\n"
                ln += 3
            ln += 1
        matrices += ']\n'
    with open('apps/machine/core/commands/tools/matrices.py', 'w') as f:
        f.write(matrices)
