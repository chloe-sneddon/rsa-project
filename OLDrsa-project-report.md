# Project Report - RSA and Primality Tests

## Baseline

### Design Experience

I did the design experience with Mae Evans, Brynlee Tew, and Boston Sharp in the class. We talked about 
the homework and how each of the methods worked together. We discussed how we were going to implement
the methods mostly using the pseudocode we talked about in class. We discussed the questions
we had about ModExp, Fermat Primality Testing, and Prime Number Generation. We also discussed
the questions provided in the project overview. We discussed the time and
space complexity of each of the different aspects of this part of the project.

### Theoretical Analysis - Prime Number Generation

#### generate_large_prime & Fermat & mod_exp

#### Time 

The theoretical Big-O time that it takes to generate a random prime number is O(n^4)
where n is the number of bits of the large prime number. This is because the maximum number
of iterations through generate_large_prime is n times. Each iteration calls fermat
which calls mod_exp. Theoretically, mod_exp will take O(n^3) time since the time
complexity of multiplication is O(n^2) and it will perform this action n times. This 
is then used k times (this is a constant and will be dropped in the final analysis) in 
fermat and then max recursively n times in generate_large_prime. This brings our final 
conclusion of O(n^4).

#### Space

The stack depth of generate_large_prime is O(n) since each time it fails, it will start 
another recursion.
Each recursion will store the var x (which is a number of n-bits) and then the number of bits 
in the method signature (n_bits which is constant and most likely be a small number of bits 
because the largest number of bits we would use to represent that for our machines would be about 11 or 12 bits 
(4096 being a 12 bit number)
this would also be proportional to the size of n-bits meaning that this will be an insignificant
figure in our calculations).
Since the expected recursion for generating a prime of n-bits is O(n) (this is assuming that the prime density for an
n-bit number = 1/n). The space complexity of generate_large_prime would then be O(n^2).

mod_exp will have a stack depth of O(n) since the number of times it recurses/iterates will be O(logy) where y
is an n-bit number. Since dividing by two strips one bit the function will recurse over each bit of y.
each recursion will store x, y, N, z each of n-bits. O(4n) or O(n)
stack depth x bit-wise memory per iteration = O(n) x O(n) = O(n^2).

note: this is for expected behavior where a randomly generated n-bit non-prime number is not regenerated many times

### Empirical Data

| N    | time (ms) |
|------|-----------|
| 64   | 1.20      |
| 128  | 6.38      |
| 256  | 31.04     |
| 512  | 777.79    |
| 1024 | 5,637.27  |
| 2048 | 57,851.45 |

### Comparison of Theoretical and Empirical Results

- Theoretical order of growth: O(n^4)
- Measured constant of proportionality for theoretical order: 
- Empirical order of growth (if different from theoretical): 
- Measured constant of proportionality for empirical order: 

![img](img.png)

*Fill me in*

## Core

### Design Experience

I did the design experience with Mae Evans, Brynlee Tew, and Boston Sharp in the class. We talked about 
the homework and how each of the methods worked together. We discussed how we were going to implement
the methods mostly using the pseudocode we talked about in class. We discussed the questions
we had about which variables need to go into which methods and then the order in which it should take place.
We talked about the ext_euclid algorithm. We also discussed
the questions provided in the project overview. We discussed the time and
space complexity of each of the different aspects of this part of the project.

### Theoretical Analysis - Key Pair Generation

#### Time 

The time complexity of this algorithm is O(n^4)

As discussed earlier the Big-O of generating a random prime number is O(n^4) (generate_random_prime discussed above)
We do this twice so it would be O(2n^4) but dropping the constant O(n^4).
The next aspect of this algorithm is choosing an e relatively prime to (p-1)(q-1) and then finding a d such that d
is congruent to 1mod(p-1)(q-1). These are both done in the same step (ext_euclids). 

The time complexity of this 
step is O(n^3) for the following reasons. Extended Euclid's recursively calls itself at worst
b times or \[O(n)]. In each of the recursions of ext_euclid (except the last), four things happen
1. a%b which as discussed in class is O(n^2)
2. a//b which is O(n^2)
3. (a//b)*y (focusing on the multiplication) which is O(n^2)
4. x - (a//b)*y (focusing on the subtraction) which is O(n)

If we take these all together it would be O(3n^2+n) or O(n^2) then multiply it by the recursion complexity O(n)
we get O(n^3) for choosing e and finding d.

Coming back to generate_key_pairs we see that the ext_euclids is placed in a for loop that will iterate anywhere from 1 to
the length of primes. This is a constant so it can be dropped. The rest of this function will occupy less time 
d%pq being O(n^2) and so we will say that the overall theoretical time complexity of generating the key pairs is **O(n^4)**.

#### Space
The recursion depth of generate_key_pairs is 1
As discussed above, generate_large_primes will be O(n^2). This occurs twice but they do not happen concurrently so at once
it is only O(n^2).
The following variables are stored in memory while running:
- p, q (both n-bit numbers) O(n)
- N (this is a 2n-bit number since N=p*q) O(2n)
- pq (~2n-bit since pq = (p-1)*(q-1). Most likely p-1 and q-1 individually have the same number of bits as p and q) O(2n)
- e (max 7-bit number) O(7)
- d (up to 2n-bit) O(2n)
so overall storing would be O(7n+7) or O(n)

Now discussing ext_euclid:
Recursion depth: as discussed in the time analysis above calls itself at worst b times or O(n).
For each individual recursion, 
- a (2n-bit number at the most at the start) (this then shrinks upon each iteration)
- b (at most 7-bit number since at the start b=e) (this will also shrink each iteration)
- z (at most 2n-bit number since it is a variation of a)
- x (at most n-bits)
- y (at most n-bits)
- In total this would be O(6n+7) or O(n)

now multiplying this by the recursion depth O(n)*O(n) = O(n^2) in total for ext_euclid space complexity.

going back to generate_key_pairs the overall time complexity would be **O(n^2)**. since this is the largest theoretical 
calculation from the algorithm that came from implementing ext_euclid.

### Empirical Data

| N    | time (ms) |
|------|-----------|
| 64   | 2.49      |
| 128  | 10.96     |
| 256  | 39.35     |
| 512  | 905.09    |
| 1024 | 4,628.53  |
| 2048 | 39,595.36 |

### Comparison of Theoretical and Empirical Results

- Theoretical order of growth: *copy from section above* 
- Measured constant of proportionality for theoretical order: 
- Empirical order of growth (if different from theoretical): 
- Measured constant of proportionality for empirical order: 

![img](img.png)

*Fill me in*

## Stretch 1

### Design Experience

*Fill me in*

### Theoretical Analysis - Encrypt and Decrypt

#### Time 

*Fill me in*

#### Space

*Fill me in*

### Empirical Data

#### Encryption

| N    | time (ms) |
|------|-----------|
| 64   |           |
| 128  |           |
| 256  |           |
| 512  |           |
| 1024 |           |
| 2048 |           |

#### Decryption

| N    | time (ms) |
|------|-----------|
| 64   |           |
| 128  |           |
| 256  |           |
| 512  |           |
| 1024 |           |
| 2048 |           |

### Comparison of Theoretical and Empirical Results

#### Encryption

- Theoretical order of growth: *copy from section above* 
- Measured constant of proportionality for theoretical order: 
- Empirical order of growth (if different from theoretical): 
- Measured constant of proportionality for empirical order: 

![img](img.png)

*Fill me in*

#### Decryption

- Theoretical order of growth: *copy from section above* 
- Measured constant of proportionality for theoretical order: 
- Empirical order of growth (if different from theoretical): 
- Measured constant of proportionality for empirical order: 

![img](img.png)

*Fill me in*

### Encrypting and Decrypting With A Classmate

*Fill me in*

## Stretch 2

### Design Experience

*Fill me in*

### Discussion: Probabilistic Natures of Fermat and Miller Rabin 

*Fill me in*

## Project Review

*Fill me in*

