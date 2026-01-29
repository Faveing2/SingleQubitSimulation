import maths as maths
import math
import cmath

class operator(maths.mat4):

    def __init__(self, a_0, a_1, b_0, b_1):
        super().__init__(a_0, a_1, b_0, b_1)

class baseState(maths.vec2):

    def __init__(self, a_0, a_1):
        super().__init__(a_0, a_1)

class qubit:

    def __init__(self, base0:maths.vec2, base1:maths.vec2, initial0:float, initial1:float, relative_phase:float):

        self.base0 = base0
        self.base1 = base1

        self.state = self.base0*initial0 + self.base1*initial1*cmath.exp(relative_phase*1j)
        

if __name__ == "__main__":
    bit = qubit(maths.vec2(1,0),maths.vec2(0,1),1,1,cmath.pi/2)

    print(bit.state)
