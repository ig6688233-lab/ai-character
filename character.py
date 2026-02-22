class AICharacter:

    def __init__(self, name, gender, personality):
        self.name = name
        self.gender = gender
        self.personality = personality

        # отношения
        self.love_points = 0
        self.relationship_stage = "strangers"

        # эмоции
        self.resentment = 0
        self.jealousy = 0
        self.attachment = 0
        self.mood = "neutral"

        # личность
        self.trust = 0
        self.emotional_stability = 50
        self.pride = 50
        self.fear_of_abandonment = 30
        self.personality_stage = "base"

        # память
        self.memory = []
        self.long_memory = []
        
        # инициатива
        self.turn_counter = 0
        self.last_user_turn = 0
        self.initiative_cooldown = 0