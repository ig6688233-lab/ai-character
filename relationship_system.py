
from memory_system import add_long_memory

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

def adjust_love(character, amount):

    character.love_points += amount

    if character.love_points < 0:
        character.love_points = 0

    update_relationship_stage(character)
    
def update_relationship_stage(character):

    lp = character.love_points

    if lp < 10:
        character.relationship_stage = "strangers"
    elif lp < 30:
        character.relationship_stage = "acquaintances"
    elif lp < 60:
        character.relationship_stage = "friends"
    elif lp < 90:
        character.relationship_stage = "close"
    elif lp < 120:
        character.relationship_stage = "lovers"
    else:
        character.relationship_stage = "obsession"