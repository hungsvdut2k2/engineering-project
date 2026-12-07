import logging

logging.basicConfig(level=logging.INFO)


def add(a: int, b: int) -> int:
    return a + b


if __name__ == "__main__":
    result = add(1, 2)
    logging.info(f"The result is: {result}")
