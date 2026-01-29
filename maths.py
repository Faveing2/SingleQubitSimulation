import cmath
from typing import Self

class vec2:

    def __init__(self, a_0, a_1):
        self.a_0 = complex(a_0)
        self.a_1 = complex(a_1)

    def __add__(self, vec):
        if type(vec) != vec2:
            raise TypeError

        return vec2(self.a_0 + vec.a_0, self.a_1 + vec.a_1)
    
    def __mul__(self, object):

        print(object)
        print(type(object))

        if type(object) == mat4:
            pass 
        if (type(object) == complex) or (type(object) == float) or (type(object) == int):
            return vec2(self.a_0*object,self.a_1*object)
        if type(object) == dualvec2:
            return mat4(
                object.a_0.conjugate()*self.a_0, object.a_1.conjugate()*self.a_0,
                object.a_0.conjugate()*self.a_1, object.a_1.conjugate()*self.a_1
            )
    
    def dot(self, vec):

        return self.a_0 * vec.a_0 + self.a_1 * vec.a_0
    
    def __str__(self):
        return ("a_0: " + str(self.a_0) + " a_1: " + str(self.a_1))
    
class dualvec2(vec2):

    def __init__(self, a_0, a_1):
        super().__init__(a_0, a_1)

    def __mul__(self, object):
        result = super().__mul__(object)
        if type(result) == vec2:
           return dualvec2(result.a_0.conjugate(), result.a_1.conjugate())
        else:
            return result

class mat4:

    def __init__(self, a_0, b_0, a_1, b_1):

        self.a_0 = complex(a_0)
        self.a_1 = complex(a_1)
        self.b_0 = complex(b_0)
        self.b_1 = complex(b_1)

    def __mul__(self, object):

        if type(object) == vec2:
            return vec2(object.a_0*self.a_0 + object.a_1*self.b_0, object.a_0*self.a_1 + object.a_1*self.b_1)
        if type(object) == mat4:
            return mat4(
                object.a_0*self.a_0 + object.a_1*self.b_0, object.b_0*self.a_0 + object.b_1*self.b_0,
                object.a_0*self.a_1 + object.a_1*self.b_1, object.b_0*self.a_1 + object.b_1*self.b_1,
            )
        if (type(object) == float) or (type(object) == int) or (type(object) == complex):
            return mat4(
                self.a_0*object, self.b_0*object,
                self.a_1*object, self.b_1*object
            )
        
    def __str__(self):
        return "a_0: " + str(self.a_0)+ " b_0: " + str(self.b_0) + " a_1: " + str(self.a_1)+ " b_1: " + str(self.b_1)

if __name__ == "__main__":
    test = vec2(1,1)
    test2 = vec2(1,1)
    test3 = test + test2

    test4 = vec2(1,0)
    test5 = vec2(0,1)
    test6 = test4.dot(test5)
    print(test3)
    print(test6)

    print("Testing matrix*vector multiplication. Rotation a vector 90 degrees")
    vector = vec2(1,0)
    print("Original vector: ", vector)
    rotation = mat4(
        cmath.cos(cmath.pi/2),-cmath.sin(cmath.pi/2),
        cmath.sin(cmath.pi/2),cmath.cos(cmath.pi/2)
    )

    rotated_vector = rotation*vector
    print("Rotated vector:", rotated_vector)

    print("Testing matrix*matrix multiplication")

    mat1 = mat4(
        3,2,
        1,4
    )
    mat2 = mat4(
        1,1,
        1,1
    )
    result = mat1*mat2
    print("Matrix1: " + str(mat1))
    print("Matrix2: " + str(mat2))
    print(result)

    print("Testing matrix*matrix*vector")
    final_vector = result*rotation*vector
    print(final_vector)

    print("Testing dualvector outer product")
    dualvector = dualvec2(1,1)
    normalvector = vec2(1,1)
    operator = normalvector*dualvector

    print(operator)

    print("Testing dualvec*matrix*vector")

    upState = vec2(1,0)
    downState = vec2(0,1)

    hbar = 1
    bra_down = dualvec2(0,1)
    bra_up = dualvec2(0,1)
    ket_down = vec2(0,1)
    ket_up = vec2(1,0)
    s_up_op = ket_up*bra_down*hbar

    state = ket_up*(1/4) + ket_down*(3/4)
    print(state)
    print(s_up_op*state)

