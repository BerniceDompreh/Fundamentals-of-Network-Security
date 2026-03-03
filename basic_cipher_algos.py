
import numpy as np
from math import gcd

 # 1. CAESAR CIPHER - shifts letters by a fixed number of positions in the alphabet.
print ("1. CAESAR CIPHER")

 # Encryption
def encrypt(text, shift):
    result = ""
    for char in text:
        if char.isalpha():
            base = ord('A')  # converts to ASCII value
            value = ord(char.upper())
            result += chr((value - base + shift) %26 + base)
        else:
            result += char
    return result

# Decryption
def decrypt(text, shift):
    return encrypt(text, -shift)

# Calling the function
ciphertext = encrypt("GLORY", 3)
print("Encrypted:", ciphertext)

plaintext = decrypt(ciphertext, 3)
print("Decrypted:", plaintext)


# 2. VIGENERE CIPHER - Each letter is shifted differently depending on the keyword letter
print ("\n2. VIGENERE CIPHER")

# Encryption
def vigenere_encrypt(text, key):
    text = text.upper()
    key = key.upper()
    result = ""

    for i in range(len(text)):
        if text[i].isalpha():
            shift = ord(key[i % len(key)]) - 65
            result += chr((ord(text[i]) - 65 + shift) % 26 + 65)
    return result

# Decryption
def vigenere_decrypt(text, key):
    text = text.upper()
    key = key.upper()
    result = ""

    for i in range(len(text)):
        shift = ord(key[i % len(key)]) - 65
        result += chr((ord(text[i]) - 65 - shift) % 26 + 65)
        return result

plaintext = "GLORY"
key = "KEY"

# Calling the function
text = vigenere_encrypt(plaintext, key)
print("Encrypted:", ciphertext)

decrypted = vigenere_decrypt(text, key)
print("Decrypted:", decrypted)




# 3. VERNAM CIPHER - binary idea based on XOR
print("\n3. VERNAM CIPHER")

# Encryption
def vernam_encrypt(text, key):
    result = ""
    for i in range(len(text)):
          result += chr(ord(text[i]) ^ ord(key[i % len(key)]))
    return result

# Decryption
def vernam_decrypt(cipher, key): # to recover plaintext, XOR again with the same key.
    return vernam_encrypt(cipher, key)

ciphertext = vernam_encrypt(plaintext, key)
print("Encrypted:", ciphertext)

decrypted = vernam_decrypt(ciphertext, key)
print("Decrypted:", decrypted)




# 4. Rail Fence Cipher - encryption changes the position of the letters. Letters are rearranged not replaced.

print("\n4. RAIL FENCE CIPHER")
def rail_fence_encrypt(text, rails):
    fence = [[] for _ in range(rails)]
    rail = 0  # keeps track of current row
    direction = 1   # to determine the movement.

    for char in text:              # adding characters to current rails
        fence[rail].append(char)
        rail += direction          # rail either moves up or down depending on the direction.

        if rail == 0 or rail == rails - 1:
            direction *= -1

    return "".join("".join(row) for row in fence)

# Decryption
def rail_fence_decrypt(cipher, rails):
    n = len(cipher) # determine the length of each rail




    rail_len = [0] * rails   # creates list to count letters for each rail
    rail, step = 0, 1      # step refers to direction (moving down)
    for _ in range(n):
        rail_len[rail] += 1
        rail += step
        if rail == 0 or rail == rails - 1:       # creating a zigzag pattern.
            step *= -1

    rails_list = []      # Dividing ciphertext into rails
    index = 0
    for l in rail_len:
        rails_list.append(list(cipher[index:index + l]))
        index += l

    result = []
    rail, step = 0, 1
    for _ in range(n):
        result.append(rails_list[rail].pop(0))
        rail += step
        if rail == 0 or rail == rails - 1:
            step *= -1

    return ''.join(result)



plaintext = "DISTINCTION"
encrypted = rail_fence_encrypt(plaintext, 5)
print("Encrypted:", encrypted)

decrypted = rail_fence_decrypt(ciphertext, 5)
print("Decrypted:", decrypted)



# 5. HILL CIPHER - uses matrices to encrypt data.
print("\n5. HILL CIPHER")

# Ccalculating the modular inverse of a modulo 26
def mod26_inv(a):
    for i in range(26):
        if (a * i) % 26 == 1:
            return i
    raise ValueError(f"No modular inverse for {a} mod 26")

 # finding the inverse of a key matrix (modulo 26)
def matrix_mod_inv(matrix):

    det = int(round(np.linalg.det(matrix)))      # determimamt
    # modular inverse of determinant
    det_inv = mod26_inv(det % 26)
    matrix_adj = np.round(det * np.linalg.inv(matrix)).astype(int)  # finding the adjugate matrix
    return (det_inv * matrix_adj) % 26


# Encryption
def hill_encrypt(plaintext, key_matrix):
    plaintext = plaintext.upper().replace(" ", "")
    n = key_matrix.shape[0]  # block size
    # Pad plaintext if needed
    while len(plaintext) % n != 0:
        plaintext += 'X'

    ciphertext = ""
    for i in range(0, len(plaintext), n):
        block = [ord(char) - 65 for char in plaintext[i:i + n]]
        block_vec = np.array(block)
        cipher_vec = key_matrix.dot(block_vec) % 26
        ciphertext += "".join([chr(num + 65) for num in cipher_vec])

    return ciphertext


# Decryption
def hill_decrypt(ciphertext, key_matrix):
    ciphertext = ciphertext.upper().replace(" ", "")
    n = key_matrix.shape[0]
    key_inv = matrix_mod_inv(key_matrix)

    plaintext = ""
    for i in range(0, len(ciphertext), n):
        block = [ord(char) - 65 for char in ciphertext[i:i + n]]
        block_vec = np.array(block)
        plain_vec = key_inv.dot(block_vec) % 26
        plaintext += "".join([chr(int(num) + 65) for num in plain_vec])

    return plaintext

# Example
if __name__ == "__main__":
    key_matrix = np.array([[3, 3],
                           [2, 5]])

    plaintext = "GRACE"

    encrypted = hill_encrypt(plaintext, key_matrix)
    print("Plaintext :", plaintext)
    print("Encrypted :", encrypted)

    decrypted = hill_decrypt(encrypted, key_matrix)
    print("Decrypted :", decrypted)





# 6. Playfair Cipher - encrypts two letters at the same time using a 5x5 key matrix
print("\n6. PLAYFAIR CIPHER")

def generate_playfair_matrix(key):           # creating a 5x5 matrix for encryption and decryption.
    key = key.upper().replace("J", "I")
    alphabet = "ABCDEFGHIKLMNOPQRSTUVWXYZ"
    matrix = []

    for char in key + alphabet:
        if char not in matrix:
            matrix.append(char)

    return [matrix[i:i + 5] for i in range(0, 25, 5)]


def find_position(matrix, char):            # find the row and column (position) of a letter in a matrix.
    for r in range(5):
        for c in range(5):
            if matrix[r][c] == char:
                return r, c

# Encryption
def playfair_encrypt(text, key):
    matrix = generate_playfair_matrix(key)
    text = text.upper().replace("J", "I").replace(" ", "")

    pairs = []
    i = 0
    while i < len(text):
        a = text[i]
        b = text[i + 1] if i + 1 < len(text) else "X"
        if a == b:
            pairs.append((a, "X"))
            i += 1
        else:
            pairs.append((a, b))
            i += 2

    result = ""
    for a, b in pairs:
        r1, c1 = find_position(matrix, a)
        r2, c2 = find_position(matrix, b)

        if r1 == r2:
            result += matrix[r1][(c1 + 1) % 5]
            result += matrix[r2][(c2 + 1) % 5]
        elif c1 == c2:
            result += matrix[(r1 + 1) % 5][c1]
            result += matrix[(r2 + 1) % 5][c2]
        else:
            result += matrix[r1][c2]
            result += matrix[r2][c1]

    return result


# Decyrption
def playfair_decrypt(ciphertext, key):
    matrix = generate_playfair_matrix(key)
    ciphertext = ciphertext.upper().replace("J", "I").replace(" ", "")

    # Split ciphertext into pairs
    pairs = [(ciphertext[i], ciphertext[i + 1]) for i in range(0, len(ciphertext), 2)]

    result = ""
    for a, b in pairs:
        r1, c1 = find_position(matrix, a)
        r2, c2 = find_position(matrix, b)

        if r1 == r2:
            # shift left
            result += matrix[r1][(c1 - 1) % 5]
            result += matrix[r2][(c2 - 1) % 5]
        elif c1 == c2:
            # shift up (same column)
            result += matrix[(r1 - 1) % 5][c1]
            result += matrix[(r2 - 1) % 5][c2]
        else:
            # swap columns (rectangle)
            result += matrix[r1][c2]
            result += matrix[r2][c1]

    return result

# Example
if __name__ == "__main__":

    plaintext = "MIGHTY GOD"
    key = "KEYWORD"

    # Generate the Playfair matrix
    matrix = generate_playfair_matrix(key)
    print("Playfair Matrix:")
    for row in matrix:
        print(row)

    # Encrypt
    ciphertext = playfair_encrypt(plaintext, key)
    print("\nPlaintext:", plaintext)
    print("Encrypted:", ciphertext)

    # Decrypt
    decrypted = playfair_decrypt(ciphertext, key)
    print("Decrypted:", decrypted)


