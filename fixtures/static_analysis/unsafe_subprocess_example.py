"""Static-analysis fixture only; never import or execute this file."""

import subprocess


def unsafe_example(user_supplied_value):
    subprocess.run(user_supplied_value, shell=True, check=False)
