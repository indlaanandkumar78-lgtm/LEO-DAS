import base64

text_to_encode = "Hello Python!"

encoded_text = base64.b64encode(text_to_encode.encode('utf-8')).decode('utf-8')

print(f"Original: {text_to_encode}")
print(f"Encoded:  {encoded_text}")


text_to_decode = encoded_text
decoded_text = base64.b64decode(text_to_decode.encode('utf-8')).decode('utf-8')

print(f"Decoded:  {decoded_text}")