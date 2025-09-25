import math
def foo(x):
    return x**2 + math.sqrt(x**3+1) - math.log(x+100)


def hillclimb(curVal, stepSize = 0.01, iterations=100):

    i = 0
    curX = curVal 
    bestVal = foo(curX)
    while i < iterations:
        neighbours = [ (curX + stepSize), (curX - stepSize) ]
        
        if foo(curX+stepSize) > foo(curX-stepSize):
            newX = curX + stepSize
        else:
            newX = curX - stepSize
        
        if foo(newX) > bestVal:
            curVal = newX
            bestVal = foo(newX)
        else:
            break
        
        i += 1
    return bestVal

if __name__ == "__main__":
    print(hillclimb(0,0.01, 10000))