from config import MEMORY_LIMIT, LONG_MEMORY_LIMIT

def add_short_memory(character, message):
    character.memory.append(message)

    if len(character.memory) > MEMORY_LIMIT:
        character.memory = character.memory[-MEMORY_LIMIT:]


def add_long_memory(character, text):
    character.long_memory.append(text)

    if len(character.long_memory) > LONG_MEMORY_LIMIT:
        character.long_memory = character.long_memory[-LONG_MEMORY_LIMIT:]