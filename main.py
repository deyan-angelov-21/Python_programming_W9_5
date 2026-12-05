def getValue(color: str) -> int:
    value = input(f"Insert {color}: ")
    try:
        number = int(value)
    except ValueError:
        print(f'"{value}" is non-numeric value.')
        raise ValueError
    if number < 0 or number > 255:
        print(f'Value "{number}" is out of the range 0-255.')
        raise ValueError
    return number

def showRGB(red: int, green: int, blue: int) -> None:
    print("RGB Details:")
    print(f"- Red {red} ({red:08b})")
    print(f"- Green {green} ({green:08b})")
    print(f"- Blue {blue} ({blue:08b})")
    print(f"- Hex #{red:02x}{green:02x}{blue:02x}")
    return None

def main() -> None:
    print("Program starting.")
    try:
        red = getValue("red")
        green = getValue("green")
        blue = getValue("blue")
        showRGB(red, green, blue)
    except ValueError:
        print("Couldn't perform the designed task due to the invalid input values.")
    print("Program ending.")
    return None

if __name__ == "__main__":
    main()
