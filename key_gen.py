


def bytes_to_bits(data):
    bits = []
    for byte in data:
        for i in range(8):
            bits.append((byte >> (7 - i)) & 1)
    return bits

def bits_to_bytes(bits):
    out = bytearray()
    for i in range(0, len(bits), 8):
        byte = 0
        for b in bits[i:i+8]:
            byte = (byte << 1) | b
        out.append(byte)
    return bytes(out)

def permute(bits, table):
    return [bits[i - 1] for i in table]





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




def generate_subkeys(key8):
    key_bits = bytes_to_bits(key8)

    # Apply PC1 → 56 bits
    key56 = permute(key_bits, PC1)
    C = key56[:28]
    D = key56[28:]

    subkeys = []

    for shift in LEFT_SHIFTS:
        # Left rotate
        C = C[shift:] + C[:shift]
        D = D[shift:] + D[:shift]

        # Combine and apply PC2 → 48-bit subkey
        CD = C + D
        subkeys.append(permute(CD, PC2))

    return subkeys