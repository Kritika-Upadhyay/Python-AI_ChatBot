# Test 1

import pyperclip

text = pyperclip.paste()
print(text)

# Test 2

from Client import generate_response

command = "Hey, how are you? What are you doing?"

response = generate_response(command)

print("Chatbot Response:", response)