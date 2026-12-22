from PIL import Image


def encode_image(image_path, message, output_path):
    img = Image.open(image_path)
    img = img.convert("RGB")

    binary_message = ''.join(format(ord(i), '08b') for i in message)
    binary_message += '1111111111111110'

    pixels = list(img.getdata())

    if len(binary_message) > len(pixels) * 3:
        raise ValueError("Message is too long to hide in this image!")

    new_pixels = []

    bit_index = 0

    for pixel in pixels:
        r, g, b = pixel

        if bit_index < len(binary_message):
            r = (r & ~1) | int(binary_message[bit_index])
            bit_index += 1

        if bit_index < len(binary_message):
            g = (g & ~1) | int(binary_message[bit_index])
            bit_index += 1

        if bit_index < len(binary_message):
            b = (b & ~1) | int(binary_message[bit_index])
            bit_index += 1

        new_pixels.append((r, g, b))

    img.putdata(new_pixels)
    img.save(output_path)


if __name__ == "__main__":
    message = input("Enter secret message: ")
    encode_image("chocolate.webp", message, "encoded_image.png")
    print("Message encoded successfully!")