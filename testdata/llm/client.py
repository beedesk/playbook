import openai
from anthropic import Anthropic


def build():
    first = openai.OpenAI()
    second = Anthropic()
    return first, second
