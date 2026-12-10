import streamlit as st
import random
import math

st.title("🎯 Guess the Number")

if "game_started" not in st.session_state:
    st.session_state.game_started = False
if "game_over" not in st.session_state:
    st.session_state.game_over = False
if "secret" not in st.session_state:
    st.session_state.secret = 0
if "count" not in st.session_state:
    st.session_state.count = 0
if "max_chances" not in st.session_state:
    st.session_state.max_chances = 0
    
#taking the lower and upper limit
if not st.session_state.game_started:
    lower = st.number_input("ENTER THE LOWER BOUND:", value=1, step=1)
    upper = st.number_input("ENTER THE UPPER BOUND:", value=100, step=1)
    if st.button("Start Game"):
        if lower >= upper:
            st.error("Upper bound must be greater than lower bound!")
        else:
            st.session_state.lower = int(lower)
            st.session_state.upper = int(upper)
            st.session_state.secret = random.randint(int(lower), int(upper))
            st.session_state.max_chances = round(math.log(upper - lower + 1, 2))
            st.session_state.count = 0
            st.session_state.game_started = True
            st.session_state.game_over = False
            st.rerun()


#Initializing the number of guess

else:
    st.info(
        f"You have only **{st.session_state.max_chances}** chances to guess the random integer between "
        f"**{st.session_state.lower}** and **{st.session_state.upper}**. ALL THE VERY BEST!"
    )
    st.write(f"**Attempts used:** {st.session_state.count} / {st.session_state.max_chances}")

    if not st.session_state.game_over:
        guess = st.number_input(
            "Guess a number:-",
            min_value=st.session_state.lower,
            max_value=st.session_state.upper,
            step=1,
        )

        if st.button("Submit Guess"):
            st.session_state.count += 1
            x = st.session_state.secret
            count = st.session_state.count
            max_chances = st.session_state.max_chances
            if x == guess:
                st.success(f"🎉 Congratulations you did it in {count} try!")
                st.balloons()
                st.session_state.game_over = True
            else:
                if x > guess:
                    msg = "You guessed too small!"
                    if x - guess <= 3:
                        msg += "\n\n🔥 **But you are very close**"
                    elif x - guess >= 20:
                        msg += "\n\n❄️ **AND YOU ARE VERY FAR AWAY**"
                else:
                    msg = "You Guessed too high!"
                    if guess - x <= 3:
                        msg += "\n\n🔥 **But you are very close**"
                    elif guess - x >= 20:
                        msg += "\n\n❄️ **AND YOU ARE VERY FAR AWAY**"

                if count >= max_chances:
                    st.error(f"{msg}\n\nThe number is **{x}**. Better Luck Next time!")
                    st.session_state.game_over = True
                else:
                    st.warning(msg)

    if st.button("Play Again / Reset"):
        st.session_state.game_started = False
        st.session_state.game_over = False
        st.rerun()
