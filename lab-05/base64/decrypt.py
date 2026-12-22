
import base64

with open("data.txt", "r", encoding="utf-8") as file:
    encoded_message = file.read()

decoded_bytes = base64.b64decode(encoded_message)
decoded_message = decoded_bytes.decode("utf-8")

print("Thong tin sau khi giai ma Base64:")
print(decoded_message)
