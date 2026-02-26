def create_board():
    board = []
    for row in range(8):
        board.append([])
        for col in range(8):
            if (row + col) % 2 == 1:
                if row < 3:
                    board[row].append(2)  # чёрные
                elif row > 4:
                    board[row].append(1)  # белые
                else:
                    board[row].append(0)  # пусто
            else:
                board[row].append(0)
    return board


board = create_board()
for row in board:
    print(row)
if __name__ == "__main__":
    pass