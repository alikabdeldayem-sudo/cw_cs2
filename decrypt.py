from key_gen import _permute, generate_subkeys, bytes_to_bits, bits_to_bytes
from encrypt import f_function, IP, FP

#same thing but reversed
def decrypt_block(block8: bytes, key8: bytes) -> bytes:
    #Decrypt one 8 byte block then returns 8 bytes.
    bits = bytes_to_bits(block8)

    bits = _permute(bits, IP)
    L, R = bits[:32], bits[32:]

    subkeys = generate_subkeys(key8)[::-1]

    for k in subkeys:
        new_R = [l ^ f for l, f in zip(L, f_function(R, k))]
        L, R = R, new_R

    pre = R + L
    plain_bits = _permute(pre, FP)
    return bits_to_bytes(plain_bits)