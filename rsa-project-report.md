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

#### mod_exp
```py
def mod_exp(x: int, y: int, N: int) -> int:
    if y == 0:                  # O(1) - comparison is constant
        return 1                # O(1) - return is constant time
    z = mod_exp(x,y//2,N)       # O(n^2) - division is O(n^2) see explanation below 
                                # about recursion
    if y%2 == 0:                # O(n^2) and O(1) - comparison is constant, modular division is same as reg division
        return (z**2) % N       # O(n^2) both multiplication (z*z) and division are O(n^2)
    else:                       # O(1)
        return (x*(z**2)) % N   # O(n^2) multiplication and division are done in O(n^2)
```

#### Time 

The complexity of the first and second lines are constant. Comparisons and returns can be done in constant time $O(1)$.  

The complexity of the third line is two pieces (the recursion of the method and the modular division):
1. modular division occurs in $O(n^2)$ as discussed in class.
2. since y is an n-bit number that is divided by 2 each iteration (this will lower the bit size by one each time),
the number of iterations will be n or $O(n)$.

The complexity of the next line is $O(n^2)$ since modular division is also $O(n^2)$ as discussed in class.
The complexity of the return (z**2) % N:
1. z**2 where z is an n-bit number (it is always mod N this is the max it will be).
Since we can think of this as multiplication z*z we know this is $O(n^2)$.
2. The complexity of mod N is the same, $O(n^2)$, as discussed in class.

This would make the overall complexity of this line $O(2n^2)$ or more correctly $O(n^2)$.

The last line is similar to what was discussed directly above but with the added $x*...$. Since x is an n-bit number this
would be $O(2n^2) + O(n^2) = O(3n^2)$ or $O(n^2)$.

The overall time complexity will be the recursion complexity times the individual complexity.
$O(n^2)*O(n) = $**$O(n^3)$**    **O(n^3)**


#### Space
The stack depth of mod_exp is $O(n)$ since the maximum number of times it recurses/iterates (as discussed above in
point 2 of line 3 discussion) is n-bit times.

The following variables will occupy space while executing the algorithm:
- x (int between 1 and n-bits)
- y (n-bit int most likely and worst case)
- N (n-bit int)
- z (will be in mod N so worse case is n-bit)

Each taking into account these 4 variables the space complexity for a single iteration is 
$O(4n)$ or $O(n)$.

The overall space complexity is the single iteration complexity multiplied by the complexity of iterations.
$O(n)*O(n) =$**$O(n^2)$**    **O(n^2)**


#### fermat
```py
def fermat(N: int, k: int) -> bool:
    if N < 2:                       # O(1) - comparison is constant
        return False                # O(1) - returning is constant
    if N == 2 or N == 3:            # O(1) - comparing is constant
        return True                 # O(1) - returning is constant
    
    for i in range (k):             # O(k) - k is constant

        a = random.randint(2,N-1)   # O(log(n)) - see explanation below
        if mod_exp(a,N-1,N) != 1:   # O(n^3) - discussed above
            return False            # O(1) - returning is constant
    return True                     # O(1) - returning is constant
```

#### Time
The complexity of the first through fourth lines is constant time since comparisons and returns can be executed in
constant time.

The time complexity of the for loop is O(k). Since k is a constant, we can leave this out of our calculations for 
the rest of the algorithm.

The time complexity of randint is most likely done in $O(\log(n)$ 
[randint stack discussion link](https://stackoverflow.com/questions/66669290/what-is-time-complexity-of-generating-number-from-uniformint-x-int-y-function)

The complexity of mod_exp as discussed above is $O(n^3)$ the comparison does not affect this line's overall time complexity

Therefore, the overall time complexity of this method is $O(n^3)$

#### Space
The stack depth of fermat is 1 since it is not recursive
The method has the following variables that contribute to their space complexity:
- N (n-bit number)
- k (assuming k is smaller than N)
- a (at most an n-bit number)

I am assuming that random.randint has a smaller space complexity than mod_exp
The final factor to consider for this function is mod_exp. As discussed above the space complexity for this method is 
$O(n^2)$ 

In conclusion, the overall space complexity would be **$O(n^2)$** **O(n^2)**

#### miller-rabin
```py
def miller_rabin(N: int, k: int) -> bool:
    u = N - 1                       # O(n) - subtracting, O(1) setting a var is constant
    r = 0                           # O(1) - setting var is constant
    if N < 2:                       # O(1) - comparing is constant
        return False                # O(1) - returning is constant
    if (N == 2) or (N == 3):        # O(1) - comparing is constant
        return True                 # O(1) - returning is constant
    
    while u%2 == 0:                 # O(n^2) modular division, O(log(u)) recursion
        u = u//2                    # O(n^2) division
        r = r + 1                   # O(n) addition

    for i in range (k):             # O(k) k is a constant -> O(1)
        a = random.randint(2,N-2)   # O(log(n)) discussed in above sections
        x = mod_exp(a,u,N)          # O(n^3) discussed above
        
        if x == 1 or x == N-1:      # O(1) - comparison is constant
            continue                # O(1) - returning is constant

        for j in range (r-1):       # O(n) - recursion: see explanation below, O(n) subtraction
            x = mod_exp(x*x,1,N)    # O(n^3) mod_exp, O(n^2) multiplication
            if x == N-1:            # O(1) - comparison is constant O(n) subtraction
                return True         # O(1) - returning is constant
            if x == 1:              # O(1) - comparison is constant
                return False        # O(1) - returning is constant
        else:                       # O(1) - else is constant
            return False            # O(1) - returning is constant
            
    return True                     # O(1) - returning is constant
```

#### Time
The aspects of this method that impact the time complexity more significantly are the for loop in range K, the for loop in range
(r-1) and mod_exp.
1. for i in range (k) - The time complexity will be $O(1)$ since k is constant.
2. mod_exp is called in the above for loop. discussed earlier mod_exp is $O(n^3)$. Since this will iterate a constant number
of times, we can say that thus far $O(n^3)$.
3. for j in range (r-1) r is the number of times you can divide N-1 by 2. Each division by 2 reduces the total number of 
bits by one. This means that the loop will iterate through for each bit in N-1. Since N-1 can at most have the same number of bits
as N, we can say that the big-O of this loop is $O(n)$.
4. in this above for loop, mod_exp is called. The time complexity of mod_exp is $O(n^3)$ which is contained in a $O(n)$ for loop

Therefore, the overall time complexity of this function is $O(n^4)$ **O(n^4)**.

#### Space
The stack depth of this method is 1 since it does not recurse on itself.
The following variables will be stored while running miller-rabin:
- N - $O(n)$ since it is an n-bit number
- k - $O(1)$ since it is a constant (assuming this will not be very large bit-wise)
- u - $O(n)$ since the largest u could be is n-1 bits. Dividing by two will strip a bit
- r - $O(n)$ at the worst case, r would be roughly n (even if in most cases this is not true, this variable will not affect overall space
complexity because it does not recurse, and it is impossible for it to be larger than n)
- i - $O(1)$ it is a constant that is less than or equal to k. see k for further explanation
- j - $O(n)$ as discussed above, worst case for r would be roughly n. Because of this, we can say that at worst case j would not exceed $O(n)$
- x - $O(n)$ mod_exp returns x in mod-space of N therefore this will not exceed n-bits.
The following methods will be called with the following space complexities:
- mod_exp $O(n^2)$ as discussed above
- randint assuming the space complexity of this method is $O(n)$ since the random number generation should not 
require much more than the n-bit number it generates.

The overall space complexity is therefore is $O(n^2)$ **O(n^2)**

#### generate_large_prime
```py
def generate_large_prime(n_bits: int) -> int:
    x = random.getrandbits(n_bits)          # O(log(n)) - see explanation below
    if fermat(x,20):                        # O(n^3) - discussed above
        return x                            # O(1) - returning is constant
    else:                                   # O(1) - else is constant
        x = generate_large_prime(n_bits)    # O(n) recursively
    return x                                # O(1) - returning is constant
```

#### Time
The complexity of the first line is $O(log(n))$ assuming that it works similarly to randint.
[randint stack discussion link](https://stackoverflow.com/questions/66669290/what-is-time-complexity-of-generating-number-from-uniformint-x-int-y-function)

As discussed above, the time complexity for fermat is $O(n^3)$ 
*note: if rabin_miller was used here instead of fermat it would increase the theoretical time complexity of generate_large_prime.*

Notice lastly, this function is recursive. After doing some research, the proportionality of prime numbers to n bits is 
roughly equal to $\frac{2.885}{n}$. This means the expected number of trials that it will take to generate a prime of n_bits
is O(n). (further explained in link below)
[proportionality of primes link](https://mathworld.wolfram.com/PrimeNumberTheorem.html)

In conclusion, the time complexity of generate_large_primes is $O(n^3) * O(n) = O(n^4)$  **O(n^4)**

#### Space
The stack depth of this algorithm is $O(n)$ as stated above in the time complexity recursive discussion.
This is due to the proportionality proof cited in the link of the section directly above.

For each recursion the variables that occupy space are:
- n_bits (n_bits will be an integer of the number of bits. This integer will most likely not get much higher than 12 bits)
- x (n-bit number)

running the fermat method will occupy space. As stated above this will be $O(n^2)$
In conclusion, the space complexity of this function is the complexity of all iterations times the complexity of 
a single iteration. $O(n^2) * O(n) = O(n^3)$ **O(n^3)**.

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

- Theoretical order of growth: $O(n^4)$ **O(n^4)**
- Measured constant of proportionality for theoretical order:  **4.534449661150575e-06**
- Empirical order of growth (if different from theoretical): $O(n^{3.19})$ **O(n^{3.19})**
- Measured constant of proportionality for empirical order: **1.31429219201896e-06**

![graph](base_graph.png)

The theoretical and measured order of growth are different but very close. The possible
difference we see could be due to fermat's average case being lower than O(n) and therefore
not running mod_exp as much and lowering the overall observed time complexity.

## Core

### Design Experience

I did the design experience with Mae Evans, Brynlee Tew, and Boston Sharp in the class. We talked about 
the homework and how each of the methods worked together. We discussed how we were going to implement
the methods mostly using the pseudocode we talked about in class. We discussed the questions
we had about which variables need to go into which methods and then the order in which it should take place.
We talked about the ext_euclid algorithm. We also discussed the questions provided in the project overview. 
We discussed the time and space complexity of each of the different aspects of this part of the project.

### Theoretical Analysis - Key Pair Generation

#### ext_euclid
```py
def ext_euclid(a: int, b: int) -> tuple[int, int, int]:
    if b == 0:                      # O(1) - comparing is constant
        return 1,0,a                # O(1) - returning is constant

    x,y,z = ext_euclid(b,a%b)       # O(n) recursively, O(n^2) for modular division
    return y, x-((a//b)*y), z       # O(n^2) - division and multiplication, O(n) subtraction
```

#### Time
The first two lines of this function are constant time because comparisons and returns can be accomplished in constant time.

The next line of this method will be broken into pieces
1. recursion: ext_euclid can recurse at most b times. Since b is an integer of size n-bits we can say $O(n)$ time.
2. a%b we know from previous discussion in this file and in class that modular division is $O(n^2)$

Continuing to the next line we find three following operations:
1. a//b which we know is $O(n^2)$ from our class discussions
2. (a//b)*y (focusing on the multiplication) which is $O(n^2)$
3. x - (a//b)*y (focusing on the subtraction) which is O(n) as we know from our class discussion on basic mathematical operation's
time complexity.

Altogether it would be $O(3n^2+n)$ or $O(n^2)$ multiplied by the recursion complexity $O(n)$ which gives us **$O(n^3)$** **O(n^3)**

#### Space
Recursion depth: as discussed in the time analysis above, ext_euclid calls itself at worst b times or $O(n)$.

For each individual recursion the following variables are being stored: 
- a (at the start, 2n-bit number at the most) (this then shrinks upon each iteration)
- b (at most 7-bit number since at the start b=e) (this will also shrink each iteration)
- z (at most 2n-bit number since it is a variation of a)
- x (at most n-bits)
- y (at most n-bits)
- In total this would be $O(6n+7)$ or $O(n)$

now multiplying this by the recursion depth $O(n)*O(n) = O(n^2)$ **O(n^2)** in total for ext_euclid space complexity.

#### generate_key_pairs
```py
def generate_key_pairs(n_bits) -> tuple[int, int, int]:
    p = generate_large_prime(n_bits)        # O(n^4) - function discussed above
    q = generate_large_prime(n_bits)        # O(n^4) - function discussed above

    N = p*q                                 # O(n^2) - multiplication
    pq = (p-1)*(q-1)                        # O(n^2) - multiplication, O(n) subtraction

    e = 0                                   # O(1) - setting var is constant
    d = 0                                   # O(1) - setting var is constant
    for i in range (len(primes)):           # O(1) - length of primes is constant

        x,d,z = ext_euclid(pq,primes[i])    # O(n^3) - discussed above

        if z == 1:                          # O(1) - comparison is constant
            e = primes[i]                   # O(1) - setting var is constant
            break                           # O(1) - breaking is constant

    d = d % pq                              # O(n^2) - modular division

    if e == 0 or d == 0:                    # O(1) - comparison is constant
        raise Exception("No relatively prime number to (p-1)(q-1)")     # O(1) - raising exception is constant (basically like a return)
    return N, e, d                          # O(1) - returning is constant
```

#### Time
As previously stated, generate_large_prime has a time complexity of $O(n^4)$. This method is called twice but not concurrently
so we can say that the time complexity up to this point is $O(n^4)$.

Continuing to the next two lines (N = p*q AND pq = (p-1)*(q-1)) the time complexity of multiplication is $O(n^2)$

Skipping over the setting of variables, we come to the next major part in the code. The for loop. The for loop will
be completed in constant time (the length of primes). We can drop this constant for now and focus on the other aspects 
of the function that will affect the theoretical time complexity.

Next we arrive at ext_euclid. As stated above, ext_euclids will be $O(n^3)$.

The next piece of code has to deal with comparing and setting variables as well as breaking from the for loop. As this will not 
help us determine the big-O of the method because these operations can be done in constant time we will skip over them.

Now examining d = d % pq we know that this operation has a time complexity of $O(n^2)$ because of the modular division. This was
proved in our class discussions.

Finally, the return and comparing of variables does not affect the time complexity of these methods.

In conclusion the overall time complexity of this method will be **$O(n^4)$**

#### Space
This method does not recurse. We will analyze the components of space complexity without the added complexity of recursion

The recursion depth of generate_key_pairs is 1
As discussed above, generate_large_primes will be $O(n^3)$.
The following variables are stored in memory while running:
- p, q (both n-bit numbers) $O(n)$
- N (this is a 2n-bit number since N=p*q) $O(2n)$
- pq (~2n-bit since pq = (p-1)*(q-1). Most likely p-1 and q-1 individually have the same number of bits as p and q) $O(2n)$
- e (max 7-bit number) $O(7)$
- d (up to 2n-bit) $O(2n)$
so overall space complexity would be $O(n^3)$ **O(n^3)**.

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

- Theoretical order of growth: **$O(n^4)$** **O(n^4)**
- Measured constant of proportionality for theoretical order: **1.3924443919677287e-08**
- Empirical order of growth (if different from theoretical): **$O(n^{2.87})$** **O(n^{2.87})**
- Measured constant of proportionality for empirical order: **1.070685240101902e-05**

![graph](core_graph.png)

The expected analysis does not match the theoretical analysis. A couple of reasons for this could be that my 
collected data has some abnormalities (it completed faster than what would be normal) or my calculations over
compensated for the worst run time. It could also be a result of my above hypothesis of fermat
average case being much lower than the worst case. Overall, this is the better problem to have that the implementation is running
faster than what is expected. fermat proportionality of primes

## Stretch 1

### Design Experience

I did the design experience with Mae Evans, Brynlee Tew, and Boston Sharp in the class. We talked about 
the homework and how each of the methods worked together. We discussed how we were going to implement
the methods mostly using the pseudocode we talked about in class.
We talked about the math and how to encrypt using the private or public key. We talked about how
encryption can happen with either key but needs to be decrypted by the other key not used
to encrypt. We also discussed the questions provided in the project overview. We discussed the time and
space complexity of each of the different aspects of this part of the project.

### Theoretical Analysis - Encrypt and Decrypt

#### read_key
```py
def read_key(key_file: Path) -> Tuple[int, int, int, int]:
    """
    Returns: (n_bytes, plain_bytes, N, exponent)
    n_bytes    = modulus size in bytes (for ciphertext chunking)
    plain_bytes= safe plaintext block size (< N) to avoid m >= N
    """
    N_str, exponent_str = key_file.read_text().splitlines()     # O(n) read_text(), O(n) splitlines()
    N = int(N_str)                                              # O(n), see explanation below
    exponent = int(exponent_str)                                # O(n), type conversion
    n_bytes = (N.bit_length() + 7) // 8                         # O(n) subtraction, O(n^2) division
    plain_bytes = (N.bit_length() - 1) // 8  # ensure m < N     # O(n^2) modular division, O(n) subtraction
    if plain_bytes <= 0:                                        # O(1) comparison
        raise ValueError("Modulus too small.")                  # O(1) return/throwing error is constant
    return n_bytes, plain_bytes, N, exponent                    # O(1) return error is constant
```
#### Time
Assuming that opening a file is O(1), read_text would be O(n) because the key file contains
a prime number of n-bits which we can assume is constant based on the possible e values in our primes array. 
Similarly, splitlines will have to iterate through each bit to find \n. This would be O(n)

Time complexity of converting a string to an int is O(n) based on the following discussion board:
[type conversion stack overflow discussion link](https://stackoverflow.com/questions/4483189/convert-string-to-number-vice-versa-complexity).

Based on this and comments above, I am estimating the overall time complexity for read_key to be **O(n^2)**

#### Space

The stack depth of this algorithm is 1 since it does not recurse on itself.
The following variables occupy space while running this method:
- key_file: this is the file path to where the key is stored. We will assume that this is constant O(1)
- N_str & exponent_str: O(n) together these will be the size of the key file (let the bits be represented by k)
- N: O(n) where n is a prime number with n bits
- exponent: this is e in our algorithms. When generating 
- n_bytes: O(1) since this is a single integer
- plain_bytes O(1) since this is a single integer.

The following functions will be called and use memory
- read_text() O(k) since this will load in memory everything in the key file
- split_lines() same as above
- bit_length() should be O(1) because python objects store additional data like their bit length see the following
python documentation link: [documentation link](https://docs.python.org/3/library/stdtypes.html)

In conclusion, it would be **O(n)**.

#### chunks
```py
def chunks(b: bytes, size: int) -> Iterable[bytes]:
    for i in range(0, len(b), size):           
        yield b[i:i + size]                    
```
#### Time 
The time complexity of this method would be **O(n)** because each bit will be copied exactly once (this method would not work
if a bit could appear in multiple chunks)

#### Space
The space complexity of this method is **O(n)**.

#### decide_mode
```py
def decide_mode(input_len: int, n_bytes: int) -> Literal["encrypt", "decrypt"]:
    # Heuristic: ciphertext length must be a multiple of n_bytes
    return "decrypt" if input_len % n_bytes == 0 else "encrypt"   # O(n^2)
```
#### Time 
The overall time complexity of this algorithm comes down to modular division O(n^2) since it does not recurse.

#### Space
The space complexity of this method will never be greater than O(n) since the modular division will shrink the number and
could not increase the max bit storage.

#### add_len_header_and_pad
```py
def add_len_header_and_pad(plain: bytes, plain_bytes: int) -> bytes:
    header = len(plain).to_bytes(HeaderSize, "big")         # O(log(n)) discussed below
    data = header + plain                                   # O(n) addition, O(1) setting a var is constant
    rem = len(data) % plain_bytes                           # O(n^2) modular division, O(1) setting a var is constant
    if rem:                                                 # O(1) return time is constant
        data += b"\x00" * (plain_bytes - rem)               # O(n^2) multiplication, O(n) addition and subtraction
    return data                                             # O(1) return time is constant
```
#### Time
The time complexity of to_bytes is O(log(n)) according to the python documentation
[Link to documentation](https://docs.python.org/3/library/stdtypes.html)

The overall time complexity would then be **O(n^2)** since there is no recursion or iteration.

#### Space
The stack depth of this method is 1.

The following variables are stored during execution:
- plain O(n) input var
- plain_bytes O(1) single int
- header O(1) this is a constant
- data O(n) since data = header + plain and plain is O(n)
- rem O(1) single int
- headerSize O(1) this is a constant

The following methods are used during execution:
- to_bytes - assuming that this is O(n) based on the earlier examination of the python documentation.
- len() - as discussed earlier this is an object feature so it is O(1) since it simply returns the value.

Therefore, the overall time complexity of this algorithm will be **O(n)**.

#### strip_len_header_and_unpad
```py
def strip_len_header_and_unpad(decrypted: bytes) -> bytes:
    if len(decrypted) < HeaderSize:                                 # O(1) comparison
        raise ValueError("Decrypted data too short for header.")    # O(1) return/error throwing
    L = int.from_bytes(decrypted[:HeaderSize], "big")               # O(n) assuming that this iterates through each bit
    body = decrypted[HeaderSize:HeaderSize + L]                     # O(n) addition, O(1) accessing a feature of an object
    if len(body) != L:                                              # O(1) comparison and len (described above) are constant
        raise ValueError("Decrypted length header mismatch.")       # O(1) return/error throwing
    return body                                                     # O(1) return/error throwing
```
#### Time 
The overall time complexity of this algorithm is **O(n)**.

#### Space
The stack depth of this function is 1 since it does not recurse.

The largest variable that will be stored in this method is body which will be decrypted + headerSize. Since headerSize
is constant we can say that the space complexity of this algorithm is O(n)

#### transform
```py
def transform(
    data: bytes,
    N: int,
    exponent: int,
    in_chunk_bytes: int,
    out_chunk_bytes: int,
) -> bytes:
    out = []                                                        # O(1) assigning a var is constant
    for block in chunks(data, in_chunk_bytes):                      # O(n) recursion, assuming the max number of chunks = n bits
        if len(block) != in_chunk_bytes:                            # O(1) len and comparison are constant
            raise ValueError("Input not aligned to chunk size.")    # O(1) return/error throwing is constant
        x = int.from_bytes(block, "big")                            # O(n) assuming that this iterates through each bit
        y = mod_exp(x, exponent, N)                                 # O(n^3) stated above
        out.append(y.to_bytes(out_chunk_bytes, "big"))              # O(log(n)) to_bytes as stated in add_len_header_and_pad
    return b"".join(out)                                            # O(n) assuming the join copies each byte
```
#### Time 
The overall time complexity of this function is **O(n^3)**.

#### Space
The stack depth of this function is 1 since it does not recurse on itself.

The no variable in this method (we don't have a matrix) will be greater than a constant multiple of O(n).
The space complexity of mod_exp is O(n^2) as discussed above.

The overall space complexity of this function is **O(n^2)**

#### main
```py
def main(key_file: Path, message_file: Path, output_file: Path):
    """
    Encrypt or decrypt `message_file` and write the result in `output_file`.

    Heuristic:
      - If input length is multiple of modulus-bytes: treat as ciphertext (decrypt).
      - Otherwise: treat as plaintext (encrypt).
    """
    n_bytes, plain_bytes, N, exponent = read_key(key_file)                  # O(n^2) where 
    input_bytes = message_file.read_bytes()                                 # O(n) assuming it goes over each byte only once

    mode = decide_mode(len(input_bytes), n_bytes)                           # O(n) as determined above

    start = time()                                                          # O(1) assuming the time method is constant

    if mode == "encrypt":                                                   # O(1) comparison is constant
        prepared = add_len_header_and_pad(input_bytes, plain_bytes)         # O(n^2) as discussed above
        # plaintext blocks -> ciphertext blocks
        result = transform(                                                 # O(n^3) as discussed above
            prepared, N, exponent, in_chunk_bytes=plain_bytes, out_chunk_bytes=n_bytes
        )
    else:
        # ciphertext blocks -> plaintext blocks
        decrypted_blocks = transform(                                       # O(n^3) as discussed above
            input_bytes, N, exponent, in_chunk_bytes=n_bytes, out_chunk_bytes=plain_bytes
        )
        result = strip_len_header_and_unpad(decrypted_blocks)               # O(n) as discussed above

    print(f"{mode} in {time() - start:.6f} seconds")                        # O(1) assuming printing to console is constant
    output_file.write_bytes(result)                                         # O(1) assuming printing to file is constant
```
#### Time 
The overall time complexity of this algorithm is **O(n^3)**

#### Space
The stack depth of this function is 1 since it does not recurse on itself.

The no variable in this method (we don't have a matrix) will be greater than a constant multiple of O(n).
The space complexity of mod_exp is O(n^2) as discussed above.

The following functions and their space complexities will contribute to space complexity understanding:
- read_key O(n) where k is the message
- chunks O(n)
- decide_mode O(n)
- add_len_header_and_pad O(n)
- strip_len_header_and_unpad O(n)
- transform O(n^2)

Therefore, the overall space complexity of main is **O(n^2)**

### Empirical Data

#### Encryption

| N    | time (ms) |
|------|-----------|
| 64   | 0.02      |
| 128  | 0.02      |
| 256  | 0.02      |
| 512  | 0.03      |
| 1024 | 0.08      |
| 2048 | 0.135     |

#### Decryption

| N    | time (ms) |
|------|-----------|
| 64   | .22       |
| 128  | 0.75      |
| 256  | 3.18      |
| 512  | 7.95      |
| 1024 | 53.92     |
| 2048 | 362.58    |

### Comparison of Theoretical and Empirical Results

#### Encryption

- Theoretical order of growth: **O(n^3)**
- Measured constant of proportionality for theoretical order: **2.2085150703787804e-09**
- Empirical order of growth (if different from theoretical): **O(n^{0.58})**
- Measured constant of proportionality for empirical order: **0.0011525549920487598**

![graph](encryption_runtime.png)

My theoretical order of growth was extremely inaccurate. I think a couple of places I could have gone wrong was assuming
that encryption and decryption will take the same time. Additionally, there could have been a variable in main that I 
thought could be represented as a function of n when it had a different bit size input and could not be represented that way.
I think this is most likely where I went wrong in my calculations.

#### Decryption

- Theoretical order of growth: **O(n^3)**
- Measured constant of proportionality for theoretical order: **1.397659070789814e-07**
- Empirical order of growth (if different from theoretical): **O(n^{2.09})**
- Measured constant of proportionality for empirical order: **2.8851781209082224e-05**

![graph](decryption.png)

This fits much better than the encryption calculation which makes me believe that my decryption 
calculations above were in fact correct.

### Encrypting and Decrypting With A Classmate
I encrypted and decrypted a file with both Mae Evans and Brynlee Tew. It was really fun honestly!
Brynlee sent me a nice message. At first the encryption from Mae didn't work but turns
out there was something wrong with her mod_exp so it was encrypting incorrectly.

## Stretch 2

### Design Experience
I did the design experience with Brynlee Tew and Boston Sharp in the class. We talked about 
the miller rabin algorithm from the text book. We talked about our generate large prime method
and how this could be used instead of fermat's algorithm. We discussed how we were going to implement
the miller rabin algorithm. We took turns explaining the algorithm.

### Discussion: Probabilistic Natures of Fermat and Miller Rabin 

In the text book it talks about the proportionality of prime numbers found in n-bits. This proportionality can be used
as a probability of how many attempts in fermat's or miller rabin's algorithms until a prime number is produced.
I think this affected heavily the difference I observed in my empirical vs observed data. Additionally, 

## Project Review

I met with Brynlee Tew and Mae Evans to do the project review. We talked about our observed and empirical differences.
It was nice to know that my data wasn't super inaccurate and that we had most of the same theoretical time complexity 
assumptions. One thing we noticed is that our empirical data was very similar. I would like to further investigate in
the future the average run time instead of the big-o. 

