import random
import math

def f(x):
    return x**2 + math.sin(x**2+2)

def simulated_annealing(foo, xo, temp, min_temp, cooling):

    cur_x = xo
    best_x = xo
    best_e = foo(xo)
    cur_e = foo(xo)

    while temp > min_temp:
        new_x = random.uniform(cur_x - 1, cur_x + 1)
        new_e = foo(new_x)

        if new_e < cur_e or random.random() < math.exp((cur_e - new_e)/temp):
            cur_e = new_e
            cur_x = new_x

            if new_e < best_e:
                best_e = new_e
                best_x = cur_x
        temp *= cooling
    print(best_x, best_e)
if __name__ == "__main__":
    simulated_annealing(f, 10, 1000, 10, 0.99)