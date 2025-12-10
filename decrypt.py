from key_gen import bytes_to_bits, bits_to_bytes, _permute, generate_subkeys
from encrypt import f_function, IP, FP


# Decrypt one 8-byte block (same as encrypt but reversed keys)

def decrypt_block(block8: bytes, key8: bytes) -> bytes:
    bits = bytes_to_bits(block8)
    bits = _permute(bits, IP)
    L, R = bits[:32], bits[32:]
    subkeys = generate_subkeys(key8)[::-1]
    
    
    for k in subkeys:
        newR = [l ^ f for l, f in zip(L, f_function(R, k))]
        L, R = R, newR
    return bits_to_bytes(_permute(R + L, FP))