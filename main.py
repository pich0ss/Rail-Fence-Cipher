def encrypt_rail_fence(plaintext, rails):
    if rails == 1:
        return plaintext

    grid = [""] * rails
    current_row = 0
    direction_down = False

    for char in plaintext:
        grid[current_row] += char

        if current_row == 0 or current_row == rails - 1:
            direction_down = not direction_down

        if direction_down:
            current_row += 1
        else:
            current_row -= 1

    return "".join(grid)


def decrypt_rail_fence(ciphertext, rails):
    if rails == 1:
        return ciphertext

    grid = [["\n" for i in range(len(ciphertext))] for j in range(rails)]
    direction_down = None
    row = 0
    col = 0

    for i in range(len(ciphertext)):
        if row == 0:
            direction_down = True
        if row == rails - 1:
            direction_down = False

        grid[row][col] = "*"
        col += 1
        if direction_down:
            row += 1
        else:
            row -= 1

    index = 0
    for i in range(rails):
        for j in range(len(ciphertext)):
            if grid[i][j] == "*" and index < len(ciphertext):
                grid[i][j] = ciphertext[index]
                index += 1

    result = []
    row = 0
    col = 0

    for i in range(len(ciphertext)):
        if row == 0:
            direction_down = True
        if row == rails - 1:
            direction_down = False

        if grid[row][col] != "*":
            result.append(grid[row][col])
            col += 1

        if direction_down:
            row += 1
        else:
            row -= 1

    return "".join(result)


def main():
    print("Transposition Cipher Rail Fence")
    original_text = input("Enter the plaintext message: ")

    while True:
        try:
            key = int(input("Enter the number of rails integer: "))
            if key < 1:
                print("Invalid input Please enter an integer greater than zero")
                continue
            break
        except ValueError:
            print("Invalid input Please enter a valid integer for the key")

    encrypted_message = encrypt_rail_fence(original_text, key)
    print("\nEncrypted Message: ", encrypted_message)

    decrypted_message = decrypt_rail_fence(encrypted_message, key)
    print("Decrypted Message: ", decrypted_message)


if __name__ == "__main__":
    main()