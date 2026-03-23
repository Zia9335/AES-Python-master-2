__author__ = 'yousefhamza'

from aes import AES


# Add PKCS#7 padding so the plaintext length becomes a multiple of 16 bytes.
# AES in this project works on 16-byte (128-bit) blocks.
def pad(text_bytes):
    pad_len = 16 - (len(text_bytes) % 16)
    return text_bytes + bytes([pad_len] * pad_len)


# Remove PKCS#7 padding after decryption.
# This helper is not used in this demo, but it matches the style of the other files.
def unpad(padded_bytes):
    pad_len = padded_bytes[-1]
    return padded_bytes[:-pad_len]


# Demo plaintext.
# It is exactly 16 characters long, so it already fills one AES block.
text = "AAAAAAAAAAAAAAAA"

# Convert the string into raw bytes because AES operates on bytes, not Python strings.
text_bytes = text.encode()

# Apply padding so the block-handling logic stays consistent with the other demos.
padded_bytes = pad(text_bytes)


# --- Double AES Setup ---
# In Double AES, we encrypt the same plaintext twice using two different keys:
#   C = E(K2, E(K1, P))
#
# Here we intentionally use very small key values for demonstration.
# The AES class accepts them as integers, and they are effectively treated as
# 128-bit values with leading zeros.
# This is NOT secure real-world key usage; it is only for a toy attack demo.
K1 = 0x0001
K2 = 0x0002

# Create two AES instances, one for each key.
aes1 = AES(K1)
aes2 = AES(K2)


# Take the first 16 bytes only, because the AES implementation encrypts one block at a time.
# The padded plaintext is longer than 16 bytes after PKCS#7 padding, but this demo uses
# just a single known plaintext-ciphertext pair.
block_int = int.from_bytes(padded_bytes[:16], byteorder='big')

# Perform Double AES encryption:
#   first encrypt with K1
#   then encrypt the result again with K2
cipher_block = aes2.encrypt(aes1.encrypt(block_int))

# Show the final ciphertext for the chosen plaintext block.
print("Ciphertext block:", hex(cipher_block))


# --- Meet-in-the-Middle Attack ---
# A naive brute-force attack on Double AES would try every (K1, K2) pair.
# If each key has N possibilities, that costs N^2 operations.
#
# Meet-in-the-middle reduces the work by:
# 1. Encrypting the plaintext with every possible K1 candidate.
# 2. Decrypting the ciphertext with every possible K2 candidate.
# 3. Looking for a matching middle value.
#
# Because this is a classroom demo, we search only a tiny 8-bit key space.
possible_keys = range(0x0000, 0x00FF)  # 8-bit demo space


# Step 1:
# Encrypt the known plaintext block with every possible K1 candidate.
# Store the intermediate result in a dictionary:
#   intermediate_value -> candidate K1
#
# If the real K1 is in the search space, one of these intermediate values
# should match the value produced in Step 2.
forward_map = {}
for k1 in possible_keys:
    aes_tmp = AES(k1)
    mid_val = aes_tmp.encrypt(block_int)
    forward_map[mid_val] = k1


# Step 2:
# Decrypt the known ciphertext with every possible K2 candidate.
# If the decrypted value matches one of the stored intermediate values,
# then we have found a candidate key pair (K1, K2).
for k2 in possible_keys:
    aes_tmp = AES(k2)
    mid_val = aes_tmp.decrypt(cipher_block)
    if mid_val in forward_map:
        print(f"Potential key pair found: K1={hex(forward_map[mid_val])}, K2={hex(k2)}")


# Important note:
# A match in the middle gives a potential key pair, not always a guaranteed unique answer.
# To confirm the real keys, we can test the candidate pair on additional
# plaintext-ciphertext pairs. If the pair keeps matching, confidence increases.
