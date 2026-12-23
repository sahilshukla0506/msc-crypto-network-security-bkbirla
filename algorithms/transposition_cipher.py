def encrypt(text, key):
    text = text.replace(" ", "").upper()
    rows = len(text) // key
    if len(text) % key != 0:
        rows += 1
    matrix = [[' ' for _ in range(key)] for _ in range(rows)]
    index = 0
    for i in range(rows):
        for j in range(key):
            if index < len(text):
                matrix[i][j] = text[index]
                index += 1
    ciphertext = ""
    for j in range(key):
        for i in range(rows):
            ciphertext += matrix[i][j]
    return ciphertext

def decrypt(ciphertext, key):
    rows = len(ciphertext) // key
    if len(ciphertext) % key != 0:
        rows += 1
    matrix = [[' ' for _ in range(key)] for _ in range(rows)]
    index = 0
    for j in range(key):
        for i in range(rows):
            if index < len(ciphertext):
                matrix[i][j] = ciphertext[index]
                index += 1
    plaintext = ""
    for i in range(rows):
        for j in range(key):
            plaintext += matrix[i][j]
    return plaintext

plaintext = "Hello, World!"
key = 4
cipher_text = encrypt(plaintext, key)
print("Encrypted:", cipher_text)
decrypted_text = decrypt(cipher_text, key)
print("Decrypted:", decrypted_text)
