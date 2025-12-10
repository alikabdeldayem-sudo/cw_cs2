from key_gen import _permute, generate_subkeys, bytes_to_bits, bits_to_bytes
from encrypt import f_function, IP, FP


def decrypt_block(block8, key8bytes):
    
    #Decrypts one single 8 byte DES block.

    bits = bytes_to_bits(block8)
    bits = _permute(bits, IP)
    L, R = bits[:32], bits[32:]

    subkeys = generate_subkeys(key8bytes)[::-1]  # reverse for decryption

    for k in subkeys:
        L, R = R, [l ^ f for l, f in zip(L, f_function(R, k))]

    preout = R + L
    out_bits = _permute(preout, FP)
    return bits_to_bytes(out_bits)