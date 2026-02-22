def evolve_personality(character):

    if character.love_points > 60:
        character.trust += 2

    if character.resentment > 30:
        character.emotional_stability -= 2

    if character.jealousy > 20:
        character.fear_of_abandonment += 2

    character.trust = max(0, min(100, character.trust))
    character.emotional_stability = max(0, min(100, character.emotional_stability))
    character.fear_of_abandonment = max(0, min(100, character.fear_of_abandonment))

    if character.trust > 70 and character.emotional_stability > 60:
        character.personality_stage = "mature"
    elif character.fear_of_abandonment > 60:
        character.personality_stage = "dependent"
    elif character.emotional_stability < 30:
        character.personality_stage = "unstable"
    else:
        character.personality_stage = "base"