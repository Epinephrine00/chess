
class InvalidMovementException(Exception):
    def __init__(self, pos):
        super().__init__(self, f'Invalid Movement of Piece at {pos}')

class InvalidPositionException(Exception):
    def __init__(self, pos):
        super().__init__(self, f'Invalid Position of Piece at {pos}')

# 동일한 기물이 같은 위치로 이동할 수 있는 경우,
# 예를 들어 Knight가 각각 a3, a5에 있는 경우
# 둘 모두 c4로 이동 가능함. 이 때, a3 Knight가 c4로 이동하면
# N3c4로 표기하고, 같은 열이 아니라 같은 행에 있는경우,
# 예를 들어 Knight가 각각 a3, c3에 있는 경우
# 둘 모두 b5로 이동 가능함. 이 때, a3 Knight가 b5로 이동하면
# Nab5의 형태로 표기함.
# 같은 열에 있는 경우 움직인 기물의 기존 행 번호를 표기, 
# 같은 행에 있는 경우 움직인 기물의 기존 열 번호를 표기함.
# 열도 행도 다르지만 같은 위치로 이동할 수 있는 경우, 열 번호로 표기함(Nab5)
# 킹이 g열로 캐슬링하는 경우 O-O, c열로 캐슬링하는경우 O-O-O


# Pawn Bishop Knight Rook Queen King

class ChessBoard:
    '''
    board[0][0] : a1 / board[7][7] : h8
    
    values :
        0 - empty cell
        0X - white pieces
        1X - black pieces

    X :
        1 - Pawn
        2 - Rook
        3 - Knight
        4 - Bishop
        5 - Queen
        6 - King
    '''
    board = (
        ( 2,  3,  4,  5,  6,  4,  3,  2),
        ( 1,  1,  1,  1,  1,  1,  1,  1),
        ( 0,  0,  0,  0,  0,  0,  0,  0),
        ( 0,  0,  0,  0,  0,  0,  0,  0),
        ( 0,  0,  0,  0,  0,  0,  0,  0),
        ( 0,  0,  0,  0,  0,  0,  0,  0),
        (11, 11, 11, 11, 11, 11, 11, 11),
        (12, 13, 14, 15, 16, 14, 13, 12)
    )
    def __init__(self):
        pass
    def __call__(self):
        return self.board
    #def __repr__(self):
    #    return self.board

class Piece:
    pos = (-1, -1)
    def __init__(self, color:bool, position:tuple[str|int, int]):
        self.color = color
        self.pos = self._translatePosition(position)
        pass

    def move(self, position:tuple[str|int, int], board:tuple[tuple[int]]) -> bool:
        if self._isValidMovement(position, board):
            self.pos = self._translatePosition(position)
        else:
            return False
    
    def _isValidMovement(self, position:tuple[str|int, int], board:tuple[tuple[int]]) -> bool:
        pass

    def _translatePosition(self, position:tuple[str|int, int]) -> tuple[int, int]|bool:
        x, y = position

        if type(x) == type(str()):
            x = ord(x.lower())-97
            print(x)
        if self._isValidPosition((x,y)):
            return (x,y)
        else:
            raise InvalidPositionException(self.pos)
    
    def _isValidPosition(self, position:tuple[int, int]) -> bool:
        x, y = position
        if 0<=x and x<8 and 0<=y and y<8:
            return True
        else:
            return False


class Pawn(Piece):
    '''
    Pawn. a basic piece of chess. 
    '''
    def __init__(self, color:bool, position:tuple[str|int, int]):
        '''
        if color : the piece is white
        else : the piece is black
        '''
        pass
        super().__init__(color, position)

    def move(self, position:tuple[str|int, int], board:tuple[tuple[int]], enPassantAble:list[tuple[int, int]]) -> bool:
        if self._translatePosition(position) in enPassantAble:
            pass
    def _isValidMovement(self, position:tuple[str|int, int], board:tuple[tuple[int]], enPassantAble:list[tuple[int, int]]) -> bool:
        direction = 1 if self.color else -1
        isFirstMove = (self.color and self.pos[1]==1) or ((not self.color) and self.pos[6]==1)
        '''
        direction 방향이 막혀있지 않을 때 : direction 방향으로 1칸
            isFirstMove 일 때 : direction 방향으로 2칸
        대각선 칸에 적 기물이 있을 때 : 
        '''
        if board[self.pos[0]][self.pos[1]+direction]==0:
            pass
        else:
            pass
            

if __name__=='__main__':
    p = Piece(True, ('a', 0))
    pawn1 = Pawn(True, ('a', 1))
    pawn1._

    b = ChessBoard()
    print('\n'.join([' '.join("%02d"%(j) for j in i) for i in b()]))