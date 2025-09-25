import sys
from time import time
# argparse and random imported from last semester's project
import argparse
import random
sys.setrecursionlimit(10000)

#   x {int between 2 and one less than the random prime}
#   y {N-1}
#   N {random prime number of n-bits}
def mod_exp(x: int, y: int, N: int) -> int:
    if y == 0:
        return 1
    z = mod_exp(x,y//2,N)

    if y%2 == 0:
        return (z**2) % N
    else:
        return (x*(z**2)) % N

#   N {random prime of n-bits}
#   k {test k number of times int}
def fermat(N: int, k: int) -> bool:
    if N < 2: 
        return False
    if N == 2 or N == 3:
        return True
    
    for i in range (k):

        a = random.randint(2,N-1)
        if mod_exp(a,N-1,N) != 1:
            return False
    return True


def miller_rabin(N: int, k: int) -> bool:
    u = N - 1
    r = 0
    if N < 2: 
        return False
    if (N == 2) or (N == 3):
        return True
    
    while u%2 == 0:
        u = u//2
        r = r + 1

    for i in range (k):
        a = random.randint(2,N-2)
        x = mod_exp(a,u,N)
        
        if x == 1 or x == N-1:
            continue

        for j in range (r-1):
            x = mod_exp(x*x,1,N)
            if x == N-1:
                return True
            if x == 1:
                return False
        else:
            return False
            
    return True


def generate_large_prime(n_bits: int) -> int:
        x = random.getrandbits(n_bits)
        if fermat(x,20):
            return x
        else:
            x = generate_large_prime(n_bits)
        return x

def main(n_bits: int):
    start = time()
    large_prime = generate_large_prime(n_bits)
    print(large_prime)
    print(f'Generation took {time() - start} seconds')


if __name__ == '__main__':
    main(int(sys.argv[1]))
