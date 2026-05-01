def add(a: int, b: int) -> int:
    return a + b


if __name__ == "__main__":
    print("Enter two integers:")
    a = int(input("a: "))
    b = int(input("b: "))
    print(f"{a} + {b} = {add(a, b)}")