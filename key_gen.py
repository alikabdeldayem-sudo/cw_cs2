
#permintation 1: drop the 64 bits to 56 bits removing 8

PC1 = [57,49,41,33,25,17,9, 1,58,50,42,34,26,18,
10,2,59,51,43,35,27,19, 11,3,60,52,44,36,
63,55,47,39,31,23,15, 7,62,54,46,38,30,22,
14,6,61,53,45,37,29,21, 13,5,28,20,12,4]


PC2 = [14,17,11,24,1,5, 3,28,15,6,21,10,
23,19,12,4,26,8, 16,7,27,20,13,2,
41,52,31,37,47,55, 30,40,51,45,33,48,
44,49,39,56,34,53, 46,42,50,36,29,32]


# How many left shifts each round
SHIFTS = [1,1,2,2,2,2,2,2, 1,2,2,2,2,2,2,1]




def _permute(bits, table):
# Reorder the bits according to the table.
    return [bits[i-1] for i in table]




def _left_shift(bits, amount):
    return bits[amount:] + bits[:amount]




def bytes_to_bits(b):
    return [(byte >> i) & 1 for byte in b for i in range(7,-1,-1)]







def bits_to_bytes(bits):
    return bytes(int("".join(str(b) for b in bits[i:i+8]), 2) for i in range(0,len(bits),8))





def bits_to_bytes(bits):
    if len(bits) % 8 != 0:
        raise ValueError('bits length must be a multiple of 8')
    out = bytearray()
    for i in range(0, len(bits), 8):
        byte = 0
        for bit in bits[i:i+8]:
            byte = (byte << 1) | bit
        out.append(byte)
    return bytes(out)


def generate_subkeys(key8: bytes):
    if len(key8) != 8:
        raise ValueError('Key must be 8 bytes')
    bits = bytes_to_bits(key8)
    key56 = _permute(bits, PC1)
    C = key56[:28]
    D = key56[28:]
    subkeys = []
    for s in SHIFTS:
        C = _left_shift(C, s)
        D = _left_shift(D, s)
        subkeys.append(_permute(C + D, PC2))
    return subkeys