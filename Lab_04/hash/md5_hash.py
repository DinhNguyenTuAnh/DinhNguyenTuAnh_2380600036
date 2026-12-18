import math

def left_rotate(value, shift):
    return ((value << shift) | (value >> (32 - shift))) & 0xFFFFFFFF

def md5(message):
    # Initial values
    a0 = 0x67452301
    b0 = 0xEFCDAB89
    c0 = 0x98BADCFE
    d0 = 0x10325476

    original_length = len(message)
    message = bytearray(message)

    # Padding
    message.append(0x80)

    while len(message) % 64 != 56:
        message.append(0)

    message += (original_length * 8).to_bytes(8, "little")

    # Shift amounts
    shifts = (
        [7, 12, 17, 22] * 4
        + [5, 9, 14, 20] * 4
        + [4, 11, 16, 23] * 4
        + [6, 10, 15, 21] * 4
    )

    # Constants
    constants = [
        int(abs(math.sin(i + 1)) * (2 ** 32))
        for i in range(64)
    ]

    for offset in range(0, len(message), 64):
        block = message[offset:offset + 64]

        words = [
            int.from_bytes(block[i:i + 4], "little")
            for i in range(0, 64, 4)
        ]

        a, b, c, d = a0, b0, c0, d0

        for i in range(64):
            if i < 16:
                f = (b & c) | (~b & d)
                g = i
            elif i < 32:
                f = (d & b) | (~d & c)
                g = (5 * i + 1) % 16
            elif i < 48:
                f = b ^ c ^ d
                g = (3 * i + 5) % 16
            else:
                f = c ^ (b | ~d)
                g = (7 * i) % 16

            temp = d
            d = c
            c = b

            value = (a + f + constants[i] + words[g]) & 0xFFFFFFFF
            b = (b + left_rotate(value, shifts[i])) & 0xFFFFFFFF
            a = temp

        a0 = (a0 + a) & 0xFFFFFFFF
        b0 = (b0 + b) & 0xFFFFFFFF
        c0 = (c0 + c) & 0xFFFFFFFF
        d0 = (d0 + d) & 0xFFFFFFFF

    return (
        a0.to_bytes(4, "little")
        + b0.to_bytes(4, "little")
        + c0.to_bytes(4, "little")
        + d0.to_bytes(4, "little")
    ).hex()


def main():
    input_string = input("Nhap chuoi can bam: ")
    md5_hash = md5(input_string.encode("utf-8"))

    print("Ma bam MD5 cua chuoi '{}': {}".format(
        input_string, md5_hash
    ))


if __name__ == "__main__":
    main()
