import streamlit as st

from toolbox.tic_tac_toe_freiren import Board

st.title("Tic-Tac-Toe")
st.caption("by Nicolas Freire")

if "tic_tac_toe_board" not in st.session_state:
    st.session_state["tic_tac_toe_board"] = Board()
board = st.session_state["tic_tac_toe_board"]


def play_turn(row, column):
    if board.make_move(row, column, "X") and board.winner() is None:
        board.computer_move()


def new_game():
    st.session_state["tic_tac_toe_board"] = Board()


winner = board.winner()
draw = board.is_draw()
game_over = winner is not None or draw

if winner == "X":
    st.success("You win!")
elif winner == "O":
    st.info("The computer wins!")
elif draw:
    st.info("It's a draw.")
else:
    st.write("You're X. Choose an empty square.")

for row, squares in enumerate(board.squares):
    columns = st.columns(3)
    for column, mark in enumerate(squares):
        columns[column].button(
            mark or "Empty",
            key=f"square_{row}_{column}",
            help=f"Row {row + 1}, column {column + 1}",
            disabled=game_over or bool(mark),
            on_click=play_turn,
            args=(row, column),
            width="stretch",
        )

st.button("New game", on_click=new_game)
