def garden_operations(operation_number: int):
    if operation_number == 0:
        print("Testing operation 0...")
        try:
            int("abc")
        except ValueError as e:
            raise ValueError("Caught ValueError: invalid literal for int() "
                             "with base 10: 'abc'") from e
    elif operation_number == 1:
        print("Testing operation 1...")
        try:
            5 / 0
        except ZeroDivisionError as e:
            raise ZeroDivisionError("Caught ZeroDivisionError: division by "
                                    "zero") from e
    elif operation_number == 2:
        print("Testing operation 2...")
        try:
            open("/non/existent/file", "r")
        except FileNotFoundError as e:
            raise FileNotFoundError("Caught FileNotFoundError: [Errno 2] No "
                                    "such file or directory: '/non/existent/"
                                    "file'") from e
    elif operation_number == 3:
        print("Testing operation 3...")
        try:
            "hello" + 5
        except TypeError as e:
            raise TypeError("Caught TypeError: can only concatenate str "
                            "(not \"int\") to str") from e
    elif operation_number == 4:
        print("Testing operation 4...")
        print("Operation completed successfully")


if __name__ == "__main__":
    print("=== Garden Error Types Demo ===")
    for i in range(5):
        try:
            garden_operations(i)
        except (ValueError, ZeroDivisionError,
                FileNotFoundError, TypeError) as e:
            print(e)
    print()
    print("All error types tested successfully!")
