class ChessBoard:
    def __init__(self):
        self.board = self.create_board()
        self.turn = 'white'  # white moves first

    def create_board(self):
        board = [
            ['♜', '♞', '♝', '♛', '♚', '♝', '♞', '♜'],
            ['♟', '♟', '♟', '♟', '♟', '♟', '♟', '♟'],
            ['.', '.', '.', '.', '.', '.', '.', '.'],
            ['.', '.', '.', '.', '.', '.', '.', '.'],
            ['.', '.', '.', '.', '.', '.', '.', '.'],
            ['.', '.', '.', '.', '.', '.', '.', '.'],
            ['♙', '♙', '♙', '♙', '♙', '♙', '♙', '♙'],
            ['♖', '♘', '♗', '♕', '♔', '♗', '♘', '♖']
        ]
        return board

    def print_board(self):
        print('      Player 1')
        print('  a b c d e f g h')
        for i, row in enumerate(self.board):
            print(f'{8 - i} ', end='')
            for piece in row:
                print(piece, end=' ')
            print(f'{8 - i}')
        print('  a b c d e f g h')
        print('      Player 2\n')

    def move_piece(self, start_pos, end_pos):
        start_row, start_col = start_pos
        end_row, end_col = end_pos

        piece = self.board[start_row][start_col]

        # Move validation: cannot move empty square
        if piece == '.':
            print(" Invalid move: no piece at starting position.")
            return False

        # Player 1 = white pieces (♙,♖,♘,♗,♕,♔)
        # Player 2 = black pieces (♟,♜,♞,♝,♛,♚)
        if self.turn == 'white' and piece not in "♙♖♘♗♕♔":
            print(" Invalid move: It's White's turn!")
            return False
        if self.turn == 'black' and piece not in "♟♜♞♝♛♚":
            print(" Invalid move: It's Black's turn!")
            return False

        # Perform move
        self.board[start_row][start_col] = '.'
        self.board[end_row][end_col] = piece

        # Toggle turn
        self.turn = 'black' if self.turn == 'white' else 'white'
        return True


def parse_position(pos):
    if len(pos) < 2 or len(pos) > 3:
        return None
    col = pos[0].lower()
    row = pos[1:]
    if col < 'a' or col > 'h':
        return None
    if not row.isdigit() or int(row) < 1 or int(row) > 8:
        return None
    return 8 - int(row), ord(col) - ord('a')


def main():
    chess_board = ChessBoard()
    chess_board.print_board()

    while True:
        player = 'Player 1 (White)' if chess_board.turn == 'white' else 'Player 2 (Black)'
        start_pos = input(f"{player}, enter the start position (e.g., 'e2'): ").strip()
        end_pos = input(f"{player}, enter the end position (e.g., 'e4'): ").strip()

        start_pos = parse_position(start_pos)
        end_pos = parse_position(end_pos)

        if start_pos is None or end_pos is None:
            print(" Invalid input! Use format like 'e2', 'd7', etc.")
            continue

        if chess_board.move_piece(start_pos, end_pos):
            chess_board.print_board()


if __name__ == "__main__":
    main()
