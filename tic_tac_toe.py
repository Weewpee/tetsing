#!/usr/bin/env python3
"""
Tic Tac Toe (3 in a Row) Game
This is a simple implementation of the classic Tic Tac Toe game for two players.
"""

class TicTacToe:
    def __init__(self):
        # Initialize the 3x3 board with empty spaces
        self.board = [[' ' for _ in range(3)] for _ in range(3)]
        self.current_player = 'X'
    
    def display_board(self):
        """Display the current state of the board."""
        print("\n   0   1   2")
        for i, row in enumerate(self.board):
            print(f"{i}  {row[0]} | {row[1]} | {row[2]}")
            if i < 2:
                print("  -----------")
    
    def make_move(self, row, col):
        """Make a move if the position is valid and empty."""
        if 0 <= row < 3 and 0 <= col < 3 and self.board[row][col] == ' ':
            self.board[row][col] = self.current_player
            return True
        return False
    
    def check_winner(self):
        """Check if there's a winner."""
        # Check rows
        for row in self.board:
            if row[0] == row[1] == row[2] != ' ':
                return row[0]
        
        # Check columns
        for col in range(3):
            if self.board[0][col] == self.board[1][col] == self.board[2][col] != ' ':
                return self.board[0][col]
        
        # Check diagonals
        if self.board[0][0] == self.board[1][1] == self.board[2][2] != ' ':
            return self.board[0][0]
        if self.board[0][2] == self.board[1][1] == self.board[2][0] != ' ':
            return self.board[0][2]
        
        return None
    
    def is_board_full(self):
        """Check if the board is full (tie)."""
        for row in self.board:
            if ' ' in row:
                return False
        return True
    
    def switch_player(self):
        """Switch the current player."""
        self.current_player = 'O' if self.current_player == 'X' else 'X'
    
    def play(self):
        """Main game loop."""
        print("Welcome to Tic Tac Toe (3 in a Row)!")
        print("Players will take turns. Player X goes first.")
        print("Enter row and column numbers (0-2) separated by space.")
        
        while True:
            self.display_board()
            
            # Get player input
            try:
                move = input(f"\nPlayer {self.current_player}, enter your move (row col): ")
                row, col = map(int, move.split())
                
                if self.make_move(row, col):
                    # Check for a winner
                    winner = self.check_winner()
                    if winner:
                        self.display_board()
                        print(f"\nCongratulations! Player {winner} wins!")
                        break
                    
                    # Check for a tie
                    if self.is_board_full():
                        self.display_board()
                        print("\nIt's a tie! The board is full.")
                        break
                    
                    # Switch to the other player
                    self.switch_player()
                else:
                    print("Invalid move! That position is already taken or out of bounds. Try again.")
            except ValueError:
                print("Invalid input! Please enter two numbers separated by space (e.g., '1 2').")
            except KeyboardInterrupt:
                print("\n\nGame interrupted. Thanks for playing!")
                break


def main():
    """Main function to start the game."""
    game = TicTacToe()
    game.play()
    
    # Ask if players want to play again
    while True:
        play_again = input("\nDo you want to play again? (y/n): ").lower()
        if play_again == 'y':
            game = TicTacToe()
            game.play()
        elif play_again == 'n':
            print("Thanks for playing!")
            break
        else:
            print("Please enter 'y' for yes or 'n' for no.")


if __name__ == "__main__":
    main()