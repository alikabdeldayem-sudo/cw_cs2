
from encrypt import encrypt_block
from decrypt import decrypt_block



# adding padding so i can add plain text of any legth
#it will add zeros to the end of the plain text so it can be a multiple of 8

def pad_pkcs7(data: bytes) -> bytes:
    pad = 8 - (len(data) % 8)
    return data + bytes([pad]) * pad

#stops padding when it reaches a multiple of 8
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

#the actual ineractive interface 
#select either encrypt or decrypt
    mode = input("Select mode (e=encrypt, d=decrypt): ").strip().lower()

# enter the key to lock and unlock text 
    key = input("Enter 8-byte key (ASCII): ").encode()
    if len(key) != 8:
        raise ValueError("Key must be exactly 8 bytes.")
        #this has to be 8 bits
    text = input("Enter text: ").encode()

    if mode == "e":
        result = encrypt_bytes(text, key)
        print("Encrypted (hex):", result.hex())
        #prints out the cyphertext
    elif mode == "d":
        data = bytes.fromhex(text.decode())
        #enter the same key you entered earlier 
        result = decrypt_bytes(data, key)
        print("Decrypted text:", result.decode(errors='ignore'))
        #then the cyphertexts turns into plaintext revealing the text
    else:
        print("Invalid mode.")