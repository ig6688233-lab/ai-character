import random
from dialogue_engine import generate_reply


def check_initiative(character):

    # Кулдаун
    if character.initiative_cooldown > 0:
        character.initiative_cooldown -= 1
        return None

    # === 1. Случайная инициатива (редко) ===
    if random.randint(1, 15) == 1:
        character.initiative_cooldown = 4
        return generate_reply(
            character,
            "Ты внезапно захотела сама начать разговор."
        )

    # === 2. Высокая привязанность ===
    if getattr(character, "attachment", 0) > 20:
        if random.randint(1, 10) == 1:
            character.initiative_cooldown = 5
            return generate_reply(
                character,
                "Ты скучаешь и хочешь написать первой."
            )

    # === 3. Ревность ===
    if character.jealousy > 20:
        if random.randint(1, 8) == 1:
            character.initiative_cooldown = 6
            return generate_reply(
                character,
                "Ты ревнуешь и хочешь сама поднять тему."
            )

    return None