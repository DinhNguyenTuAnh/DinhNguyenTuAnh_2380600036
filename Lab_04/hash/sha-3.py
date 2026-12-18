from Crypto.Hash import SHA3_256

def sha3(message):
    sha3_hash = SHA3_256.new()
    sha3_hash.update(message.encode("utf-8"))
    return sha3_hash.hexdigest()


def main():
    text = input("Nhap chuoi van ban: ")
    hashed_text = sha3(text)

    print("Chuoi van ban da nhap:", text)
    print("SHA-3 Hash:", hashed_text)


if __name__ == "__main__":
    main()
