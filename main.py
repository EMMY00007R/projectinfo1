ALPHABET = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
ASCII_START = 32
ASCII_END = 126


def vigenere_encrypt_basic(plaintext, key):
    ciphertext = ""
    key = key.upper()
    key_index = 0

    for char in plaintext:
        if char.isalpha():
            alphabet_index = ALPHABET.index(char.upper())
            key_shift = ALPHABET.index(key[key_index % len(key)])
            encrypted_index = (alphabet_index + key_shift) % len(ALPHABET)

            encrypted_char = ALPHABET[encrypted_index]
            ciphertext += encrypted_char if char.isupper() else encrypted_char.lower()
            key_index += 1
        else:
            ciphertext += char

    return ciphertext


def vigenere_decrypt_basic(ciphertext, key):
    plaintext = ""
    key = key.upper()
    key_index = 0

    for char in ciphertext:
        if char.isalpha():
            alphabet_index = ALPHABET.index(char.upper())
            key_shift = ALPHABET.index(key[key_index % len(key)])
            decrypted_index = (alphabet_index - key_shift) % len(ALPHABET)

            decrypted_char = ALPHABET[decrypted_index]
            plaintext += decrypted_char if char.isupper() else decrypted_char.lower()
            key_index += 1
        else:
            plaintext += char

    return plaintext


def vigenere_encrypt_ascii(text, key):
    result = ""
    key_index = 0
    ascii_range = ASCII_END - ASCII_START + 1

    for char in text:
        char_code = ord(char)
        if ASCII_START <= char_code <= ASCII_END:
            key_shift = ord(key[key_index % len(key)])
            encrypted_code = ((char_code - ASCII_START + key_shift) % ascii_range) + ASCII_START
            result += chr(encrypted_code)
            key_index += 1
        else:
            result += char

    return result


def vigenere_decrypt_ascii(text, key):
    result = ""
    key_index = 0
    ascii_range = ASCII_END - ASCII_START + 1

    for char in text:
        char_code = ord(char)
        if ASCII_START <= char_code <= ASCII_END:
            key_shift = ord(key[key_index % len(key)])
            decrypted_code = ((char_code - ASCII_START - key_shift) % ascii_range) + ASCII_START
            result += chr(decrypted_code)
            key_index += 1
        else:
            result += char

    return result


def main():
    print("Vigenère Encryption System")
    print("1. Encrypt")
    print("2. Decrypt")

    action = input("Choose option (1 or 2): ").strip()

    print("\nChoose mode:")
    print("1. Basic mode (A–Z only)")
    print("2. Advanced ASCII mode")

    mode = input("Choose mode (1 or 2): ").strip()

    text = input("Enter text: ")
    key = input("Enter key: ")

    if not key:
        print("Error: Key cannot be empty.")
        return

    # ---------- ENCRYPT ----------
    if action == "1":
        if mode == "1":
            result = vigenere_encrypt_basic(text, key)
        elif mode == "2":
            result = vigenere_encrypt_ascii(text, key)
        else:
            print("Invalid mode.")
            return

        print("\nEncrypted text:")
        print(result)

    # ---------- DECRYPT ----------
    elif action == "2":
        if mode == "1":
            result = vigenere_decrypt_basic(text, key)
        elif mode == "2":
            result = vigenere_decrypt_ascii(text, key)
        else:
            print("Invalid mode.")
            return

        print("\nDecrypted text:")
        print(result)

    else:
        print("Invalid option.")


if __name__ == "__main__":
    main()
