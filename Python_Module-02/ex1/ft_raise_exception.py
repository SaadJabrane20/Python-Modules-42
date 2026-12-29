def input_temperature(temp_str: str) -> int:
    try:
        return int(temp_str)
    except ValueError as e:
        raise ValueError(f"input_temperature error: invalid literal "
                         f"for int() with base 10: {temp_str}") from e


def test_temperature(temp: int) -> None:
    if temp > 40:
        raise ValueError(f"input_temperature error: {temp}°C is too "
                         f"hot for plants (max 40°C)")
    if temp < 0:
        raise ValueError(f"input_temperature error: {temp}°C is too cold for "
                         f"plants (min 0°C)")
    print(f"Temperature is now {temp}°C")


if __name__ == "__main__":
    print("=== Garden Temperature Checker ===")
    print()
    print("Input data is '25'")
    try:
        n = input_temperature("25")
        test_temperature(n)
    except ValueError as e:
        print(f"Caught {e}")
    print()
    print("Input data is 'abc'")
    try:
        n = input_temperature("abc")
        test_temperature(n)
    except ValueError as e:
        print(f"Caught {e}")
    print()
    print("Input data is '100'")
    try:
        n = input_temperature("100")
        test_temperature(n)
    except ValueError as e:
        print(f"Caught {e}")
    print()
    print("Input data is '-50'")
    try:
        n = input_temperature("-50")
        test_temperature(n)
    except ValueError as e:
        print(f"Caught {e}")
    print()
    print("All tests completed - program didn't crash!")
