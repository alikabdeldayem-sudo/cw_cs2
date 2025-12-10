
from key_gen import bytes_to_bits, bits_to_bytes
from encrypt import encrypt_block
from decrypt import decrypt_block


BLOCK = 8


def encrypt_bytes(data: bytes, key: bytes) -> bytes:
    if len(key) != 8:
        raise ValueError(" the key has to be 8 bytes")
    if len(data) % BLOCK != 0:
        raise ValueError("the texts length must be in multiple of 8 bytes")

    out = b""
    for i in range(0, len(data), 8):
        out += encrypt_block(data[i:i+8], key)
    return out






def decrypt_bytes(data: bytes, key: bytes) -> bytes:
    if len(key) != 8:
        raise ValueError("the key must be only 8 bytes")
    if len(data) % BLOCK != 0:
        raise ValueError("Ciphertext length must be in a multiple of 8 bytes!!")

    out = b""
    for i in range(0, len(data), 8):
        out += decrypt_block(data[i:i+8], key)
    return out



if __name__ == "__main__":
    print("DES Encryption/Decryption (8-byte blocks, no padding)")
    mode = input("Select mode (e=encrypt, d=decrypt): ").strip().lower()
    key = input("Enter 8-byte key (ASCII): ").encode()
    if len(key) != 8:
        raise ValueError("Key must be exactly 8 bytes.")
    text = input("Enter text (must be multiple of 8 bytes): ").encode()
    if len(text) % 8 != 0:
        raise ValueError("Input text must be multiple of 8 bytes.")

    if mode == "e":
        result = encrypt_bytes(text, key)
        print("Encrypted bytes:", result)
    elif mode == "d":
        result = decrypt_bytes(text, key)
        print("Decrypted text:", result.decode(errors='ignore'))
    else:
        print("Invalid mode.")