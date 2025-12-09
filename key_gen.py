
#permintation 1: drop the 64 bits to 56 bits removing 8

PC1 = [
57,49,41,33,25,17,9,
1,58,50,42,34,26,18,
10,2,59,51,43,35,27,
19,11,3,60,52,44,36,
63,55,47,39,31,23,15,
7,62,54,46,38,30,22,
14,6,61,53,45,37,29,
21,13,5,28,20,12,4
]

#compresses 56 bits to 48-bit

PC2 = [
14,17,11,24,1,5,
3,28,15,6,21,10,
23,19,12,4,26,8,
16,7,27,20,13,2,
41,52,31,37,47,55,
30,40,51,45,33,48,
44,49,39,56,34,53,
46,42,50,36,29,32
]


# number of left shifts per round
SHIFTS = [1,1,2,2,2,2,2,2,1,2,2,2,2,2,2,1]



def _permute(bitlist, table):
    return [bitlist[i-1] for i in table]




def _left_rotate(lst, n):
    return lst[n:] + lst[:n]




def generate_subkeys(key64_bits):

    if len(key64_bits) != 64:
        raise ValueError("Key must be 64 bits")


    key56 = _permute(key64_bits, PC1) # 56 bits
    C = key56[:28]
    D = key56[28:]

    subkeys = []
    for shift in SHIFTS:
        C = _left_rotate(C, shift)
        D = _left_rotate(D, shift)
        CD = C + D
        subkey = _permute(CD, PC2) # 48 bits
        subkeys.append(subkey)
    return subkeys




# Export helpers so other modules can import from key_gen
permute = _permute
left_rotate = _left_rotate




# Utility conversions, bytes to bit 


def bytes_to_bits(b: bytes):
    out = []
    for byte in b:
        bits = [(byte >> i) & 1 for i in reversed(range(8))]
        out.extend(bits)
    return out




def bits_to_bytes(bits: list):
    if len(bits) % 8 != 0:
        raise ValueError("bits length must be multiple of 8")
    out = bytearray()
    for i in range(0, len(bits), 8):
        byte = 0
    for bit in bits[i:i+8]:
            yte = (byte << 1) | bit
            out.append(byte)
    return bytes(out)

