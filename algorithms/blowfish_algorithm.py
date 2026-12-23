from Crypto.Cipher import Blowfish
from Crypto.Random import get_random_bytes

def encrypt_blowfish(key, data):
    cipher = Blowfish.new(key, Blowfish.MODE_ECB)
    ciphertext = cipher.encrypt(data)
    return ciphertext

def decrypt_blowfish(key, ciphertext):
    cipher = Blowfish.new(key, Blowfish.MODE_ECB)
    decrypted_data = cipher.decrypt(ciphertext)
    return decrypted_data

def main():
    key = get_random_bytes(16)
    plaintext = b"Hello, Blowfish!"
    ciphertext = encrypt_blowfish(key, plaintext)
    print("Ciphertext:", ciphertext.hex())
    decrypted_data = decrypt_blowfish(key, ciphertext)
    print("Decrypted:", decrypted_data.decode('utf-8'))

if __name__ == "__main__":
    main()
