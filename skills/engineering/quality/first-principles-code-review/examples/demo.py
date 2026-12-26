import base
import proposed


if __name__ == "__main__":
    for value in (None, 0, 1):
        print(value, base.page_size(value), proposed.page_size(value))
