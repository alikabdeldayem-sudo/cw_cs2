
from encrypt import encrypt_block
from decrypt import decrypt_block

# ZERO PADDING
def pad_zero(data):
    pad_len = (8 - (len(data) % 8)) % 8
    return data + b"\x00" * pad_len

def unpad_zero(data):
    return data.rstrip(b"\x00")


def encrypt_bytes(data, key):
    data = pad_zero(data)
    out = b""
    for i in range(0, len(data), 8):
        out += encrypt_block(data[i:i+8], key)
    return out


def decrypt_bytes(data, key):
    out = b""
    for i in range(0, len(data), 8):
        out += decrypt_block(data[i:i+8], key)
    return unpad_zero(out)


# Interactive mode
if __name__ == "__main__":
    print("DES Encryption/Decryption (Zero-Padding enabled)")

    mode = input("Select mode (e=encrypt, d=decrypt): ").strip().lower()
    key = input("Enter 8-byte key (ASCII): ").encode()

    if len(key) != 8:
        raise ValueError("Key must be exactly 8 bytes.")

    text = input("Enter text: ")

    if mode == "e":
        encrypted = encrypt_bytes(text.encode(), key)
        print("Encrypted (hex):", encrypted.hex())

    elif mode == "d":
        raw = bytes.fromhex(text)
        decrypted = decrypt_bytes(raw, key)
        print("Decrypted:", decrypted.decode(errors="ignore"))

    else:
        print("Invalid mode.")