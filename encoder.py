from PIL import Image

# Fungsi ubah teks ke biner
def text_to_binary(text):
    return ''.join(format(ord(c), '08b') for c in text)

# Fungsi encode
def encode_image(input_image, output_image, secret_text):
    img = Image.open(input_image)
    img = img.convert('RGB')

    binary_text = text_to_binary(secret_text) + '11111110'  
    data_index = 0

    pixels = list(img.getdata())
    new_pixels = []

    for pixel in pixels:
        r, g, b = pixel

        if data_index < len(binary_text):
            r = (r & ~1) | int(binary_text[data_index])
            data_index += 1
        if data_index < len(binary_text):
            g = (g & ~1) | int(binary_text[data_index])
            data_index += 1
        if data_index < len(binary_text):
            b = (b & ~1) | int(binary_text[data_index])
            data_index += 1

        new_pixels.append((r, g, b))

    img.putdata(new_pixels)
    img.save(output_image)

    print("Pesan berhasil disisipkan ke gambar!")

# Jalankan
encode_image("monyet.png", "monyet_stego.png", "POTONG BEBEK ANGSA")