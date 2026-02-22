from relationship_system import adjust_love
from memory_system import add_long_memory
from relationship_system import adjust_love

def analyze_user_message(character, user_message):

    if "люблю" in user_message.lower():
        adjust_love(character, 5)

    if "ненавижу" in user_message.lower():
        adjust_love(character, -5)
        character.resentment += 5

def analyze_user_message(character, message):

    text = message.lower()

    positive = ["люблю", "нравишься", "красивая"]
    negative = ["дура", "ненавижу"]
    jealousy_triggers = ["другая", "с ним", "с ней"]

    for word in positive:
        if word in text:
            adjust_love(character, 5)
            character.attachment += 2

    for word in negative:
        if word in text:
            adjust_love(character, -5)
            character.resentment += 5

    for word in jealousy_triggers:
        if word in text:
            character.jealousy += 5

    if "меня зовут" in text:
        add_long_memory(character, f"Имя пользователя: {message}")

    decay_emotions(character)


def decay_emotions(character):
    character.resentment = max(0, character.resentment - 1)
    character.jealousy = max(0, character.jealousy - 1)

def analyze_user_message(character, user_message):

    msg = user_message.lower()

    if "люблю" in msg:
        adjust_love(character, 8)
        character.attachment += 3

    if "ты милая" in msg:
        adjust_love(character, 4)

    if "ненавижу" in msg:
        adjust_love(character, -10)
        character.resentment += 8