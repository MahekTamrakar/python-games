import random
print("You are X and I am O")

def board(board_list):

    print(f"\n {board_list[0]}|{board_list[1]}|{board_list[2]}")
    print("--------")
    print(f"\n {board_list[3]}|{board_list[4]}|{board_list[5]}")
    print("--------")
    print(f"\n {board_list[6]}|{board_list[7]}|{board_list[8]}\n")
def check_win(board_list,mark):
    win_lines = [(0,1,2),(3,4,5),(6,7,8),(0,3,6),(1,4,7),(2,5,8),(0,4,8),(2,4,6)]
    for a,b,c in win_lines:
        if board_list[a]==board_list[b]==board_list[c]==mark:
            return True
    return False
def game_play():
    while True:
        board_list = [1,2,3,4,5,6,7,8,9]
        board(board_list)

        while True:
            user_move = int(input("enter your move:"))
            if user_move in board_list:
                u_rep = board_list.index(user_move)

                board_list[u_rep]= "X"
            else:
                print("invalid move")
                continue
            board(board_list)
            if check_win(board_list,"X"):
                print("user won!!!!")
                break
            available = [x for x in board_list if isinstance(x,int) ]
            if not available:
                print("It's a Tie!!!!")
                break
            r=random.choice(available)
            rep=board_list.index(r)

            board_list[rep]= "O"
            print(f"Computer chose {r}:")
            board(board_list)
            if check_win(board_list,"O"):
                print("computer won!!!!")
                break
        again = input("do you want to play again (Yes or no)").strip().lower()
        if again != "y":
            print("Thanks for playing!!!!")
            break
game_play()
