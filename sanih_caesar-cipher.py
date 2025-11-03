def caesar_cipher(text, shift, mode):
    result = ""
    
    for char in text:
        if char.isalpha():  # Check if it's a letter
            base = ord('A') if char.isupper() else ord('a')
            if mode == "encrypt":
                result += chr((ord(char) - base + shift) % 26 + base)
            else:  # decrypt
                result += chr((ord(char) - base - shift) % 26 + base)
        else:
            result += char  # Keep spaces & symbols same

    return result


# User input
message = input("Enter your message: ")
shift = int(input("Enter shift value (number): "))
choice = input("Type 'encrypt' or 'decrypt': ").lower()

# Call function
output = caesar_cipher(message, shift, choice)
print("\nResult:", output)
