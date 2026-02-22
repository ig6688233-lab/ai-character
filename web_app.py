import streamlit as st
from character import AICharacter
from emotion_system import analyze_user_message
from evolution_system import evolve_personality
from dialogue_engine import generate_reply
from initiative_system import check_initiative

st.set_page_config(page_title="AI Character", layout="centered")

st.title("💬 AI Персонаж")

# ===== СОЗДАНИЕ ПЕРСОНАЖА =====

if "character" not in st.session_state:

    name = st.text_input("Имя персонажа", value="Анна")
    gender = st.selectbox("Пол", ["female", "male"])
    personality = st.selectbox(
        "Характер",
        [
            "tsundere","yandere","kuudere","dandere","deredere",
            "himedere","kamidere","sadodere","mayadere","bokodere",
            "uzadere","ojoudere","darudere","nyandere","usodere",
            "roudere","kekkondere","shundere","tsuntsundere",
            "bodere","hinedere","undere","yakudere","kireidere",
            "oshidere","koudere","nemuidere"
        ]
    )

    if st.button("Создать"):
        st.session_state.character = AICharacter(name, gender, personality)
        st.session_state.chat_history = []
        st.rerun()

# ===== ЧАТ =====

if "character" in st.session_state:

    character = st.session_state.character

    st.divider()

    # вывод истории
    for sender, message in st.session_state.chat_history:
        with st.chat_message(sender):
            st.write(message)

    user_input = st.chat_input("Напиши сообщение...")

    if user_input:

        character.turn_counter += 1
        character.last_user_turn = character.turn_counter

        analyze_user_message(character, user_input)
        evolve_personality(character)

        reply = generate_reply(character, user_input)

        st.session_state.chat_history.append(("user", user_input))
        st.session_state.chat_history.append(("assistant", reply))

        st.rerun()