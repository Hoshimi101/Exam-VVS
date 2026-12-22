def greet(name: str = "") -> str:
    if not name.strip():
        return "Привет, гость!"
    return f"Привет, {name}!"


if __name__ == "__main__":
    print(greet("Иван"))
    print(greet(""))
