"""
Interactive Rock, Paper, Scissors dashboard.

This application uses Streamlit to provide a graphical
interface for the procedural implementation of the game.
"""

import streamlit as st

from game_procedural import (
    get_computer_choice,
    determine_winner
)

# Configure the Streamlit page.
st.set_page_config(
    page_title="Rock, Paper, Scissors",
    page_icon="🎮",
    layout="centered"
)

# Application title and description.
st.title("✊ ✋ ✌️ Rock, Paper, Scissors")
st.write("Challenge the computer and test your luck!")

st.divider()

# Define display labels for the available choices.
choice_labels: dict[str, str] = {
    "rock": "✊ Rock",
    "paper": "✋ Paper",
    "scissors": "✌️ Scissors"
}

# Define hand emojis for the result section.
choice_emojis: dict[str, str] = {
    "rock": "✊",
    "paper": "✋",
    "scissors": "✌️"
}

# Let the player select a move.
user_choice = st.radio(
    label="🎮 Choose your move:",
    options=list(choice_labels.keys()),
    format_func=lambda choice: choice_labels[choice],
    horizontal=True
)

# Play a new round when the button is clicked.
if st.button(
    "🎮 Play round",
    type="primary",
    width="stretch"
):

    computer_choice = get_computer_choice()
    winner = determine_winner(user_choice, computer_choice)

    st.divider()
    st.subheader("⚔️ Round Results")

    # Create separate columns for the player and computer.
    col1, col2 = st.columns(2)

    with col1:
        with st.container(border=True):
            st.subheader("👤 Your choice")
            st.title(choice_emojis[user_choice])
            st.markdown(f"**{user_choice.title()}**")

    with col2:
        with st.container(border=True):
            st.subheader("🤖 Computer's choice")
            st.title(choice_emojis[computer_choice])
            st.markdown(f"**{computer_choice.title()}**")

    # Display the outcome of the round.
    if winner == "User wins":
        st.success("🏆 Congratulations! You won!")

    elif winner == "Computer wins":
        st.error("🤖 The computer won! Try again.")

    elif winner == "It's a tie!":
        st.info("🤝 It's a tie! Play another round.")

    else:
        st.warning("Unexpected game result.")