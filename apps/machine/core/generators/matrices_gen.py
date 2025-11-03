from apps.machine.core.generators.tools.gen_values import gen_values
from apps.machine.core.generators.tools.gen_coefs import gen_coefs
from apps.machine.core.generators.tools.warn_non_uniq import warn_non_uniq


def generate_matrices():
    gen_values()
    gen_coefs()
    warn_non_uniq()
