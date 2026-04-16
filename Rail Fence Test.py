import time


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


def create_test_files():
    sizes = {"test_1kb.txt": 1024, "test_100kb.txt": 102400, "test_1mb.txt": 1048576}
    for name, size in sizes.items():
        with open(name, "w") as file:
            file.write("A" * size)
    print("Test files created successfully")


def measure_time(encrypt_function, data, key):
    start = time.perf_counter()
    encrypt_function(data, key)
    end = time.perf_counter()
    return (end - start) * 1000


def run_performance_test():
    create_test_files()
    key = 3
    file_names = ["test_1kb.txt", "test_100kb.txt", "test_1mb.txt"]

    print("\nStarting Performance Test")
    for file_name in file_names:
        with open(file_name, "r") as file:
            file_content = file.read()

        time_taken = measure_time(encrypt_rail_fence, file_content, key)
        print(file_name, "Time taken:", time_taken, "milliseconds")


if __name__ == "__main__":
    run_performance_test()