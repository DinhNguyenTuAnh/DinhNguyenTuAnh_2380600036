from flask import Flask, request, jsonify

app = Flask(__name__)


def caesar_shift(text, shift):
    result = []
    for ch in text:
        if "a" <= ch <= "z":
            result.append(chr((ord(ch) - ord("a") + shift) % 26 + ord("a")))
        elif "A" <= ch <= "Z":
            result.append(chr((ord(ch) - ord("A") + shift) % 26 + ord("A")))
        else:
            result.append(ch)
    return "".join(result)


@app.route("/api/caesar/encrypt", methods=["POST"])
def encrypt():
    data = request.get_json(force=True) or {}
    plain_text = str(data.get("plain_text", ""))
    key = int(data.get("key", 0))
    encrypted_message = caesar_shift(plain_text, key)
    return jsonify({"encrypted_message": encrypted_message})


@app.route("/api/caesar/decrypt", methods=["POST"])
def decrypt():
    data = request.get_json(force=True) or {}
    cipher_text = str(data.get("cipher_text", ""))
    key = int(data.get("key", 0))
    decrypted_message = caesar_shift(cipher_text, -key)
    return jsonify({"decrypted_message": decrypted_message})


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)