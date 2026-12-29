def input_temperature(temp_str: str) -> int:
    try:
        return int(temp_str)
    except ValueError as e:
        raise ValueError(f"Caught input_temperature error: invalid literal "
                         f"for int() with base 10: {temp_str}") from e


if __name__ == "__main__":
    print("=== Garden Temperature ===", end="\n\n")
    print("Input data is '25'")
    try:
        n = input_temperature("25")
        print(f"Temperature is now {n}°C", end="\n\n")
    except ValueError as e:
        print(f"Caught: {e}")
    print("input data is 'abc'")
    try:
        n = input_temperature("abc")
        print(f"Temperature is now {n}°C")
    except ValueError as e:
        print(f"Caught: {e}")
    print()
    print("All tests completed - program didn't crash!")
