
 # a code that implements a basic Single Key Cryptographic Algorithm Concept
 # One key is used to transform the message.
 # The same key and method are used to restore the original message.

KEY = 18960   # secret key

# transforming the message
def transform(data: str) -> str:
    result = ""
    for ch in data:
        result += chr(ord(ch) ^ KEY)
    return result

# restoring the original message
def revert(transformed_data: str) -> str:
    result = ""
    for ch in transformed_data:
        result += chr(ord(ch) ^ KEY)
    return result


message = input("Enter a message: ")
print("Input message:", message)

transformed_message = transform(message)
print("Transformed message:", transformed_message)

print("Reverted message:", revert(transformed_message))
