from math import cos, sin, pi

input_4 = [1,2,3,4]
input_2 = [1,2]

def TwiddleFactor(n):
    t1 = cos(2*pi*n)
    t2 = sin(2*pi*n)
    return t1,t2


def DFT(xn):
    X = []
    size = len(xn)
    for k in range(size):
        tempcos = 0
        tempsin = 0
        for i in range(size):
            tempcos += xn[i]*cos(2*pi*((k*i)/size))
            tempsin += xn[i]*sin(2*pi*((k*i)/size))
        tempcos = round(tempcos,2)
        tempsin = round(tempsin,2)
        if tempsin > 0:
            temp = str(tempcos) + " - j" + str(abs(tempsin))
        elif tempsin < 0:
            temp = str(tempcos) + " + j" + str(abs(tempsin))
        else:
            temp = str(tempcos)
        X.append(temp)
        
    return X    

print(DFT(input_4))