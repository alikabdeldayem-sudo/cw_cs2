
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