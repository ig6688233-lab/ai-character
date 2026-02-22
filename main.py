from character import AICharacter
from emotion_system import analyze_user_message
from evolution_system import evolve_personality
from dialogue_engine import generate_reply
from initiative_system import check_initiative


def create_character():

    name = input("Имя персонажа: ")

    print("Выбери пол:")
    print("1 — Девушка")
    print("2 — Парень")
    gender_choice = input("Выбор: ")

    gender = "male" if gender_choice == "2" else "female"

    print("\nВыбери характер:")

    personalities = {
        "1":  "tsundere",
        "2":  "yandere",
        "3":  "kuudere",
        "4":  "dandere",
        "5":  "deredere",
        "6":  "himedere",
        "7":  "kamidere",
        "8":  "sadodere",
        "9":  "mayadere",
        "10": "bokodere",
        "11": "uzadere",
        "12": "ojoudere",
        "13": "darudere",
        "14": "nyandere",
        "15": "usodere",
        "16": "roudere",
        "17": "kekkondere",
        "18": "shundere",
        "19": "tsuntsundere",
        "20": "bodere",
        "21": "hinedere",
        "22": "undere",
        "23": "yakudere",
        "24": "kireidere",
        "25": "oshidere",
        "26": "koudere",
        "27": "nemuidere"
    }

    for key, value in personalities.items():
        print(f"{key} — {value.capitalize()}")

    choice = input("Выбор: ")

    personality = personalities.get(choice, "tsundere")

    return AICharacter(name, gender, personality)


if __name__ == "__main__":

    character = create_character()

    while True:

        # +1 ход
        character.turn_counter += 1

        # Проверка инициативы
        initiative_message = check_initiative(character)
        if initiative_message:
            print(f"{character.name}: {initiative_message}")

        user_input = input("Вы: ")

        if user_input.lower() == "exit":
            break

        # фиксируем что пользователь написал
        character.last_user_turn = character.turn_counter

        # анализ эмоций
        analyze_user_message(character, user_input)

        # эволюция личности
        evolve_personality(character)

        # генерация ответа
        reply = generate_reply(character, user_input)

        print(f"{character.name}: {reply}")