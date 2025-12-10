
from encrypt import encrypt_block
from decrypt import decrypt_block


def pad_pkcs7(data: bytes) -> bytes:
    pad = 8 - (len(data) % 8)
    return data + bytes([pad]) * pad


def unpad_pkcs7(data: bytes) -> bytes:
    pad = data[-1]
    if 1 <= pad <= 8:
        return data[:-pad]
    return data


def encrypt_bytes(data: bytes, key: bytes) -> bytes:
    data = pad_pkcs7(data)
    out = bytearray()
    for i in range(0, len(data), 8):
        out.extend(encrypt_block(data[i:i+8], key))
    return bytes(out)


def decrypt_bytes(data: bytes, key: bytes) -> bytes:
    out = bytearray()
    for i in range(0, len(data), 8):
        out.extend(decrypt_block(data[i:i+8], key))
    return unpad_pkcs7(bytes(out))


if __name__ == "__main__":
    print("DES Encryption/Decryption (PKCS#7 padding enabled)")
    mode = input("Select mode (e=encrypt, d=decrypt): ").strip().lower()
    key = input("Enter 8-byte key (ASCII): ").encode()
    if len(key) != 8:
        raise ValueError("Key must be exactly 8 bytes.")
    text = input("Enter text: ").encode()

    if mode == "e":
        result = encrypt_bytes(text, key)
        print("Encrypted (hex):", result.hex())
    elif mode == "d":
        data = bytes.fromhex(text.decode())
        result = decrypt_bytes(data, key)
        print("Decrypted text:", result.decode(errors='ignore'))
    else:
        print("Invalid mode.")