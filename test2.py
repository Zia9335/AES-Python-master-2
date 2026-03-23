__author__ = 'yousefhamza'

from aes import AES

def pad(text_bytes):
    """Pad to multiple of 16 bytes using PKCS7"""
    pad_len = 16 - (len(text_bytes) % 16)
    return text_bytes + bytes([pad_len] * pad_len)

def unpad(padded_bytes):
    """Remove PKCS7 padding"""
    pad_len = padded_bytes[-1]
    return padded_bytes[:-pad_len]

text = "AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA  "
text_bytes = text.encode()
padded_bytes = pad(text_bytes)

key = 0x2b7e151628aed2a6abf7158809cf4f3c
aes = AES(key)

# Encrypt block by block
encrypted_blocks = []
for i in range(0, len(padded_bytes), 16):
    block_int = int.from_bytes(padded_bytes[i:i+16], byteorder='big')
    encrypted_blocks.append(aes.encrypt(block_int))

print("Encrypted blocks:")
for blk in encrypted_blocks:
    print(f"{blk:#0{34}x}")

# Decrypt block by block
decrypted_bytes = b''
for blk in encrypted_blocks:
    decrypted_block = aes.decrypt(blk)
    decrypted_bytes += decrypted_block.to_bytes(16, byteorder='big')

decrypted_text = unpad(decrypted_bytes).decode()
print("\nDecrypted text:")
print(decrypted_text)
