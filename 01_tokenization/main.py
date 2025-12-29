import tiktoken
enc = tiktoken.encoding_for_model("gpt-4o")

text = "Hello, world!"
tokens = enc.encode(text)
decoded_text = enc.decode(tokens)
print(f"Text: {text}")
print(f"Tokens: {tokens}")
print(f"Number of tokens: {len(tokens)}")
print(f"Decoded text: {decoded_text}")