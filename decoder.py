from PIL import Image

def decode_image(image_path):
    img = Image.open(image_path)
    pixels = list(img.getdata())

    binary_data = ""

    for pixel in pixels:
        r, g, b = pixel
        binary_data += str(r & 1)
        binary_data += str(g & 1)
        binary_data += str(b & 1)

    all_bytes = [binary_data[i:i+8] for i in range(0, len(binary_data), 8)]

    decoded_text = ""
    for byte in all_bytes:
        if byte == '11111110':  # stop marker
            break
        decoded_text += chr(int(byte, 2))

    return decoded_text

# Jalankan
hasil = decode_image("monyet_stego.png")
print("Pesan ditemukan:", hasil)