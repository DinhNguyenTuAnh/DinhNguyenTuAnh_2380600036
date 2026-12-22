
import base64

message = input("Nhap thong tin can ma hoa: ")

message_bytes = message.encode("utf-8")
encoded_bytes = base64.b64encode(message_bytes)
encoded_message = encoded_bytes.decode("utf-8")

print("Thong tin sau khi ma hoa Base64:")
print(encoded_message)

with open("data.txt", "w", encoding="utf-8") as file:
    file.write(encoded_message)

print("Da luu du lieu vao file data.txt")
