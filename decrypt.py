from key_gen import bytes_to_bits, bits_to_bytes, permute, generate_subkeys
from encrypt import f_function, IP, FP

def decrypt_block(block8, key8):
    bits = bytes_to_bits(block8)
    bits = permute(bits, IP)

    L = bits[:32]
    R = bits[32:]

    subkeys = generate_subkeys(key8)[::-1]

    for k in subkeys:
        new_L = R
        new_R = [l ^ f for l, f in zip(L, f_function(R, k))]
        L, R = new_L, new_R

    final = permute(R + L, FP)
    return bits_to_bytes(final)