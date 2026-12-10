import math

n = 10000121900243302965827
e = 65537
c = 6766138724846609572196  # <-- paste your ciphertext here

# --- factor n: one prime is small, so trial division finds it fast ---
def factor(n):
    i = 3
    while i * i <= n:
        if n % i == 0:
            return i, n // i
        i += 2
    return None

p, q = factor(n)
assert p * q == n
print("p =", p)
print("q =", q)

# --- recover private exponent ---
phi = (p - 1) * (q - 1)
d = pow(e, -1, phi)          # modular inverse (Python 3.8+)
print("d =", d)

# --- decrypt ---
m = pow(c, d, n)

def number_to_text(number: int) -> str:
    length = (number.bit_length() + 7) // 8 or 1
    return number.to_bytes(length, 'big').decode('utf-8')

print(number_to_text(m))
