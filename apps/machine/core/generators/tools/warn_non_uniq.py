from apps.machine.core.commands.tools.matrices import matrices


def warn_non_uniq():
    values = set()
    for matrix in matrices:
        value = matrix['value']
        if value in values:
            raise ValueError(value)
        values.add(value)
