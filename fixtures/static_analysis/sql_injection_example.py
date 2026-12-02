"""Static-analysis fixture only; this file is not imported or executed."""


def build_unsafe_query(user_input):
    return "SELECT * FROM users WHERE name = '" + user_input + "'"
