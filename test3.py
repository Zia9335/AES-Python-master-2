__author__ = 'yousefhamza'

from aes import AES

from PIL import Image
import io

def pad(text_bytes):
    """Pad to multiple of 16 bytes using PKCS7"""
    pad_len = 16 - (len(text_bytes) % 16)
    return text_bytes + bytes([pad_len] * pad_len)

def unpad(padded_bytes):
    """Remove PKCS7 padding"""
    pad_len = padded_bytes[-1]
    return padded_bytes[:-pad_len]

# with open("R.jpg", "rb") as f:
#     image_bytes = f.read()
# # text_bytes = image_bytes.encode()
# padded_bytes = pad(image_bytes)

# Load image properly
img = Image.open("R.jpg").convert("RGB")
pixels = list(img.getdata())

# Extract ONLY red channel
red_bytes = bytes([p[0] for p in pixels])
green_bytes = bytes([p[1] for p in pixels])
blue_bytes = bytes([p[2] for p in pixels])

# Now use this instead of full image
image_bytes = red_bytes

padded_bytes = pad(image_bytes)

key = 0x2b7e151628aed2a6abf7158809cf4f3c
aes = AES(key)

encrypted_blocks = []
for i in range(0, len(padded_bytes), 16):
    block_int = int.from_bytes(padded_bytes[i:i+16], byteorder='big')
    encrypted_blocks.append(aes.encrypt(block_int))

with open("encrypted_image_hex.txt", "w") as f:
    for blk in encrypted_blocks:
        hex_str = blk.to_bytes(16, "big").hex()  # 32 hex characters
        f.write(hex_str + "\n")

    
print("Encrypted blocks:")
for blk in encrypted_blocks:
    print(f"{blk:#0{34}x}")

        
with open("encrypted_image_bits.txt", "w") as f:
    for blk in encrypted_blocks:
        bitstring = bin(blk)[2:].zfill(128)  # 128-bit binary string
        f.write(bitstring + "\n")
        
        
decrypted_bytes = b''
for blk in encrypted_blocks:
    decrypted_block = aes.decrypt(blk)
    decrypted_bytes += decrypted_block.to_bytes(16, byteorder='big')

# Remove padding
decrypted_image_bytes = unpad(decrypted_bytes)


