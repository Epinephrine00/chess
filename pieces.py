
class InvalidMovementException(Exception):
    def __init__(self, pos):
        super().__init__(self, f'Invalid Movement of Piece at {pos}')

class InvalidPositionException(Exception):
    def __init__(self, pos):
        super().__init__(self, f'Invalid Position of Piece at {pos}')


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


if __name__=='__main__':
    p = Piece(True, ('i', 0))
