import random

class Board:
    def __init__(self):
        self.WIN_POSITIONS = [
        ['top-L', 'top-M', 'top-R'],
        ['mid-L', 'mid-M', 'mid-R'],
        ['low-L', 'low-M', 'low-R'],
        ['top-L', 'mid-M', 'low-R'],
        ['low-L', 'mid-M', 'top-R'],
        ['top-L', 'mid-L', 'low-L'],
        ['top-M', 'mid-M', 'low-M'],
        ['top-R', 'mid-R', 'low-R'],
    ]
        self.container = self.new_board()


    def new_board(self):
        return {
            'top-L': ' ', 'top-M': ' ', 'top-R': ' ',
            'mid-L': ' ', 'mid-M': ' ', 'mid-R': ' ',
            'low-L': ' ', 'low-M': ' ', 'low-R': ' ',
        }

    def draw_board(self):
        print(self.container['top-L'] + ' | ' + self.container['top-M'] + ' |' + self.container['top-R'] )
        print('- + - + -')
        print(self.container['mid-L'] + ' | ' + self.container['mid-M'] + ' |' + self.container['mid-R'] )
        print('- + - + -')
        print(self.container['low-L'] + ' | ' + self.container['low-M'] + ' |' + self.container['low-R'] )

    def check_winner(self, letter):
        for line in self.WIN_POSITIONS:
            if self.container[line[0]] == letter and self.container[line[1]] == letter and self.container[line[2]] == letter:
                return True
        return False

    def is_board_full(self):
        for value in self.container.values():
            if value == ' ':
                return False
        return True

    def free_spaces(self):
        return [key for key, value in self.container.items() if value == ' ']

    def chainge_cell_value(self, position, value):
        self.container[position] = value

    def get_cell(self, position):
        return self.container[position]


class Game:
    def __init__(self):
        self.board = Board()

    def get_player_move (self):
        while True:
            move = input('Your move (top-L): \n')
            if move in self.board.free_spaces():
                return move
            print('Invalid or occupied move. Try again')

    def get_computer_move (self, computer_letter, player_letter):
        for cell in self.board.free_spaces():
            self.board.chainge_cell_value(cell, computer_letter)
            if self.board.check_winner(computer_letter):
                self.board.chainge_cell_value(cell, ' ')
                return cell
            self.board.chainge_cell_value(cell, ' ')

        for cell in self.board.free_spaces():
            self.board.chainge_cell_value(cell, player_letter)
            if self.board.check_winner(player_letter):
                self.board.chainge_cell_value(cell, ' ')
                return cell
            self.board.chainge_cell_value(cell, ' ')

        if self.board.get_cell("mid-M") == ' ':
            return 'mid-M'

        return random.choice(self.board.free_spaces())

    def play(self):
        while True:
            self.board.container = self.board.new_board()
            player_letter = input("发即抗拒i基于 X 积分 O \n").upper()
            while player_letter not in ('X', 'O'):
                player_letter = input("i基于 X 积分 O !!! \n").upper()
            computer_letter = 'O' if player_letter == 'X' else 'X'

            turn = 'player'
            while True:
                if turn == 'player':
                    self.board.draw_board()
                    move = self.get_player_move()
                    self.board.chainge_cell_value(move, player_letter)
                    if self.board.check_winner(player_letter):
                        self.board.draw_board()
                        print('积分第 德国统发送!')
                        break
                    if self.board.is_board_full():
                        self.board.draw_board()
                        print('更应该一个打五个')
                        break
                    turn = 'computer'
                else:
                    move = self.get_computer_move(computer_letter, player_letter)
                    self.board.chainge_cell_value(move, computer_letter)
                    if self.board.check_winner(computer_letter):
                        self.board.draw_board()
                        print('护士头发如果 >:(')
                        break
                    if self.board.is_board_full():
                        self.board.draw_board()
                        print('！一样一样 和今后也！')
                        break
                    turn = 'player'

            again = input('? 胡椒粉 v 各成分 ? \n (yes/no) \n >')
            if again.lower().startswith('n'):
                break




board = Board()
game = Game()

# for cell in ['top-L', 'top-M', 'top-R']:
#    game.board.container[cell] = "X"


#    print(game.board.draw_board())
#    print(board.check_winner('X'))
#    print(board.check_winner('O'))
#    print(board.is_board_full())
#    print(board.free_spaces())
#    print(game.get_player_move())
#    game.board.chainge_cell_value('top-L', 'X')
#    game.board.chainge_cell_value('top-M', 'X')
#    print(game.get_computer_move("X", 'O'))
print('更为广泛他iu俄方银行股回复ijfeヾ(≧▽≦*)oヾ(≧▽≦*)o🤐🤐😯😏😏😚☺☺😚')
game.play()

