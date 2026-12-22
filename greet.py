def greet(name: str = "") -> str:
    if not name.strip():
        return "Hello, guest!"
    return f"Hello, {name}!"


if __name__ == "__main__":
    print(greet("Ivan"))
    print(greet(""))


