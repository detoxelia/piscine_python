def input_temperature(temp_str: str) -> int:
    temp_int = int(temp_str)

    if temp_int < 0 or temp_int > 40:
        raise ValueError("Temperature out of range")

    return temp_int


def test_temperature() -> None:
    print("=== Garden Temperature ===")

    print("Input data is '25'")
    temperature = input_temperature("25")
    print(f"Temperature is now {temperature}°C")

    print("Input data is 'abc'")
    try:
        temperature = input_temperature("abc")
    except ValueError as error:
        print(f"Caught input_temperature error: {error}")

    print("Input data is '100'")
    try:
        temperature = input_temperature("100")
    except ValueError as error:
        print(f"Caught input_temperature error: {error}")

    print("Input data is '-50'")
    try:
        temperature = input_temperature("-50")
    except ValueError as error:
        print(f"Caught input_temperature error: {error}")

    print("All tests completed - program didn't crash!")


if __name__ == "__main__":
    test_temperature()
