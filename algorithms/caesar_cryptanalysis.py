def decrypt_caesar(ciphertext, shift):
    result = ""
    for char in ciphertext:
        if char.isalpha():
            offset = ord('A') if char.isupper() else ord('a')
            result += chr((ord(char) - offset - shift) % 26 + offset)
        else:
            result += char
    return result

def caesar_cryptanalysis(ciphertext):
    for shift in range(26):
        decrypted_text = decrypt_caesar(ciphertext, shift)
        print(f"Shift {shift}: {decrypted_text}")

encrypted_text = "Khoor, Zruog!"
print(f"Encrypted: {encrypted_text}\n")
print("Cryptanalysis Results:")
caesar_cryptanalysis(encrypted_text)
