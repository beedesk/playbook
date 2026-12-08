import os
from os import environ, getenv


def load():
    first = os.environ["TOKEN"]
    second = os.getenv("TOKEN")
    third = environ["TOKEN"]
    fourth = getenv("TOKEN")
    return first, second, third, fourth
