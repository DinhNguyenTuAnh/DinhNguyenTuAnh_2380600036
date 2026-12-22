from PIL import Image


def decode_image(image_path):
    img = Image.open(image_path)
    img = img.convert("RGB")

    pixels = list(img.getdata())
    binary_message = ""

    for pixel in pixels:
        for value in pixel:
            binary_message += str(value & 1)

    message = ""
    for i in range(0, len(binary_message), 8):
        byte = binary_message[i:i + 8]

        if byte == "11111111":
            break

        message += chr(int(byte, 2))

    return message


if __name__ == "__main__":
    print(decode_image("encoded_image.png"))